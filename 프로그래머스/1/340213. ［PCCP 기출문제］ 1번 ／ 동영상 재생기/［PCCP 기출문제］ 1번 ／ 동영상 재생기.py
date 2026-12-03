def to_seconds(time_str):
    m, s = map(int, time_str.split(":"))
    return m * 60 + s

def to_time_format(seconds):
    m = seconds // 60
    s = seconds % 60
    return f"{m:02d}:{s:02d}"

def solution(video_len, pos, op_start, op_end, commands):
    video_sec = to_seconds(video_len)
    pos_sec = to_seconds(pos)
    op_start_sec = to_seconds(op_start)
    op_end_sec = to_seconds(op_end)

    if op_start_sec <= pos_sec <= op_end_sec:
        pos_sec = op_end_sec

    for cmd in commands:
        if cmd == "prev":
            pos_sec = max(0, pos_sec - 10)
        elif cmd == "next":
            pos_sec = min(video_sec, pos_sec + 10)
            
        if op_start_sec <= pos_sec <= op_end_sec:
            pos_sec = op_end_sec

    return to_time_format(pos_sec)