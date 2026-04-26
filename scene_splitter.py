def split_into_scenes(script):
    lines = script.split("\n")

    scenes = []
    for line in lines:
        line = line.strip()
        if len(line) > 5:
            scenes.append(line)

    return scenes