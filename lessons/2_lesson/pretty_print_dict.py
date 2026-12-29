def pretty_print_dict(data, level=0, step=4):
    # Выводит словарь произвольной вложенности с отступами и переносами строк
    prefix = " " * (level * step)
    child_prefix = " " * ((level + 1) * step)

    print(prefix + "{")

    keys = list(data.keys())
    for idx, key in enumerate(keys):
        val = data[key]
        tail = "," if idx != len(keys) - 1 else ""

        if isinstance(val, dict):
            print(f'{child_prefix}"{key}": ')
            pretty_print_dict(val, level + 1, step)
            print(child_prefix[:-step] + tail)
        else:
            print(f'{child_prefix}"{key}": {format_value(val)}{tail}')

    print(prefix + "}", end="")

# Вывод в виде JSON
def format_value(val):
    if isinstance(val, str):
        return '"' + val + '"'
    if val is True:
        return "true"
    if val is False:
        return "false"
    if val is None:
        return "null"
    return str(val)


if __name__ == "__main__":
    print("Пример 1")
    pretty_print_dict({
        "name": "John",
        "age": 30,
        "address": {"city": "NY", "zip": 10001}
    })

    print("\nПример 2")
    pretty_print_dict({
        "a": 1,
        "b": {"c": {"d": [1, 2, 3], "e": None}, "f": True},
        "g": "hello"
    })