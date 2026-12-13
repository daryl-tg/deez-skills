import uuid

from deezlib.superclanker.config import PLATFORM_ACTOR, PLATFORM_SOURCE
from deezlib.superclanker.domain import Trigger, trigger_id, utc_now


def ask(store, text, usage=None):
    event_id = str(uuid.uuid4())
    trigger = Trigger(
        id=trigger_id(PLATFORM_SOURCE, event_id),
        source=PLATFORM_SOURCE,
        source_event_id=event_id,
        thread_id=f"{PLATFORM_SOURCE}:{event_id}",
        actor=PLATFORM_ACTOR,
        addressed=True,
        text=text,
        parent_id=None,
        received_at=utc_now(),
        meta={} if usage is None else {"utilization": usage.utilization, "resets_at": usage.resets_at},
    )
    return trigger, store.receive(trigger)
