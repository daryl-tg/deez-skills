const cli = process.env.OM_SEED_CLI;
const dest = process.env.OM_SEED_DEST;
if (cli === undefined || dest === undefined) throw new Error("run through make-seed");

const { ensureSealReady, VaultStore } = await import(`${cli}/src/vault/index.ts`);
const { readVaultSecretReadOnly } = await import(`${cli}/src/vault/read-only.ts`);
const { llmVaultHome, withLlmVault } = await import(`${cli}/src/vault/llm-vault.ts`);
const { resolveOmHome } = await import(`${cli}/src/constants.ts`);
const { openDb } = await import(`${cli}/src/runner/db.ts`);

await ensureSealReady();
const live: string = process.env.OM_SEED_FROM ?? resolveOmHome();
const signins: string = process.env.OM_SEED_SIGNINS ?? llmVaultHome(live);

function readAll(home: string, names: readonly string[]): Array<[string, string]> {
  return names.flatMap((name): Array<[string, string]> => {
    const read = readVaultSecretReadOnly(name, home);
    if (read.kind === "unreadable") throw new Error(`${name} in ${home} cannot be read`);
    return read.kind === "value" ? [[name, read.value]] : [];
  });
}

const signinRows = readAll(signins, ["llm:auth-profiles", "llm:folded-from-homes:v1"]);
if (!signinRows.some(([name]) => name === "llm:auth-profiles")) {
  throw new Error(`no llm:auth-profiles in ${signins}`);
}
const accountRows = readAll(live, ["llm:auth-profiles", "llm:lane-salt:v2"]);

withLlmVault(dest, (store: InstanceType<typeof VaultStore>) => {
  for (const [name, value] of signinRows) store.setStringSync(name, value);
});
const db = openDb({ home: dest });
try {
  const store = new VaultStore(db, dest);
  for (const [name, value] of accountRows) store.setStringSync(name, value);
} finally {
  db.close();
}
