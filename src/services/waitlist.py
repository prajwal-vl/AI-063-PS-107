"""FIFO waitlist management."""


def add_to_waitlist(waitlist, entry):
    if any(x.entry_id == entry.entry_id for x in waitlist):
        raise ValueError('Duplicate waitlist entry')
    waitlist.append(entry)
    waitlist.sort(key=lambda x: (x.request_date, x.entry_id))
    return entry


def next_waiting(waitlist, property_id=None, room_type=None):
    for entry in sorted(waitlist, key=lambda x: (x.request_date, x.entry_id)):
        if entry.status != 'WAITING':
            continue
        if property_id is not None and entry.property_id != property_id:
            continue
        if room_type is not None and entry.requested_room_type != room_type:
            continue
        return entry
    return None


def allocate_waitlisted(entry, bed_id):
    entry.allocate(bed_id)
    return entry
