"""Read-only KiCad pcbnew routing comparison. Run with KiCad Python."""
import argparse
import csv
from collections import Counter, defaultdict
from pathlib import Path
import pcbnew as pcb

def measure(path):
    board = pcb.LoadBoard(str(path.resolve()))
    if board is None:
        raise ValueError(path)
    length, vias = Counter(), Counter()
    widths = defaultdict(Counter)
    for item in board.GetTracks():
        net = item.GetNetname() or '<no net>'
        if isinstance(item, pcb.PCB_VIA):
            vias[net] += 1
            continue
        if not isinstance(item, (pcb.PCB_TRACK, pcb.PCB_ARC)):
            raise ValueError(type(item))
        d = pcb.ToMM(item.GetLength())
        length[net] += d
        widths[net][board.GetLayerName(item.GetLayer()), pcb.ToMM(item.GetWidth())] += d
    print(path.name, round(sum(length.values()), 3), 'mm,', sum(vias.values()), 'vias')
    return length, vias, widths

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('board', type=Path)
    parser.add_argument('--before', type=Path)
    parser.add_argument('--out', type=Path, required=True, help='New CSV, never overwritten')
    args = parser.parse_args()
    if args.out.suffix.lower() != '.csv':
        parser.error('Expected .csv')
    length, vias, widths = measure(args.board)
    prev, holes, _ = measure(args.before) if args.before else (Counter(), Counter(), None)
    names = set(length) | set(vias) | set(prev) | set(holes)
    with args.out.open('x', encoding='utf-8-sig', newline='') as f:
        writer = csv.writer(f, delimiter=';')
        writer.writerow(['net','mm','vias','delta_mm','delta_vias','layer/width_mm=length_mm'])
        for n in sorted(names, key=lambda n: (prev[n]-length[n], n)):
            diff = [round(length[n]-prev[n], 4), vias[n]-holes[n]] if args.before else ['', '']
            details = ' | '.join(f'{l}/{w:g}={d:.4f}' for (l,w),d in sorted(widths[n].items()))
            writer.writerow([n,round(length[n],4),vias[n],*diff,details])

if __name__ == '__main__':
    main()
