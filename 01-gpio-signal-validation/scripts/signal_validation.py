from pathlib import Path
import argparse
from vcdvcd import VCDVCD


def main():
    parser = argparse.ArgumentParser(description='Inspect a VCD capture (first learning milestone).')
    parser.add_argument('capture', type=Path)
    args = parser.parse_args()
    vcd = VCDVCD(str(args.capture))
    print('Available signals:')
    for signal in vcd.signals:
        print(signal)
    print('Timescale:', vcd.timescale)


if __name__ == '__main__':
    main()
