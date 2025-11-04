import argparse

def parse_args():
    parser = argparse.ArgumentParser(description="SIR Simulation CLI")
    parser.add_argument("--width", type=int, help="Ширина мира")
    parser.add_argument("--height", type=int, help="Высота мира")
    parser.add_argument("--output", type=bool, dest="output", help="Файл лога (CSV)")

    args = parser.parse_args()
    # Преобразуем в словарь, убирая None
    args_dict = {k: v for k, v in vars(args).items() if v is not None}
    return args_dict