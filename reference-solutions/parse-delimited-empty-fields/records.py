def parse_record(line: str) -> list[str]:
    fields = []
    index = 0
    length = len(line)
    while True:
        if index < length and line[index] == '"':
            index += 1
            value = []
            while True:
                if index >= length:
                    raise ValueError("unterminated quoted field")
                char = line[index]
                if char == '"':
                    if index + 1 < length and line[index + 1] == '"':
                        value.append('"')
                        index += 2
                        continue
                    index += 1
                    break
                value.append(char)
                index += 1
            fields.append("".join(value))
            if index < length and line[index] != ",":
                raise ValueError("unexpected text after closing quote")
        else:
            end = line.find(",", index)
            if end == -1:
                end = length
            fields.append(line[index:end])
            index = end
        if index >= length:
            return fields
        index += 1  # skip the delimiter; a trailing delimiter yields one more empty field
        if index >= length:
            fields.append("")
            return fields
