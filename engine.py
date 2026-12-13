EVENTS = [
    {"id":"EV-01", "minute":600, "type":"deployment", "service":"payments", "text":"A synthetic deployment completed."},
    {"id":"EV-02", "minute":603, "type":"alert", "service":"payments", "text":"Synthetic error-rate alert triggered."},
    {"id":"EV-03", "minute":612, "type":"investigation", "service":"payments", "text":"An investigator found a fictional configuration mismatch."},
    {"id":"EV-04", "minute":615, "type":"runbook", "service":"payments", "text":"The fictional runbook recommends reviewing recent changes."},
    {"id":"EV-05", "minute":604, "type":"alert", "service":"unrelated", "text":"A separate synthetic alert."},
]

def timeline(service, cutoff, events=EVENTS):
    visible = sorted((event for event in events if event['service'] == service and event['minute'] <= cutoff), key=lambda event:(event['minute'], event['id']))
    return [{"id": event['id'], "time": f"{event['minute']//60:02d}:{event['minute']%60:02d}", "type": event['type'], "evidence": event['text']} for event in visible]

def run(case):
    if case not in ('early','later'): raise ValueError('Unknown scenario')
    cutoff = 605 if case == 'early' else 620
    return {'as_of': f'{cutoff//60:02d}:{cutoff%60:02d}', 'service': 'payments', 'timeline': timeline('payments', cutoff), 'notice': 'Only evidence available by the selected time is shown; no root cause is asserted.'}
