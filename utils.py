def seconds_to_hhmmss(seconds: int) -> str:
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60
    return f"{int(hours):02d}:{int(minutes):02d}:{int(secs):02d}"


def text_generator(segments):
    for seg in segments:
        yield seg.text
        
def text_timestamp_generator(segments):
    for seg in segments:
        start = seconds_to_hhmmss(seg.start)
        end = seconds_to_hhmmss(seg.end)
        time_span = f'[{start} -> {end}]'
        text = f'{time_span} {seg.text}'
        yield text