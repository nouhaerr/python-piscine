import os
import sys


def ft_tqdm(lst: range) -> None:
    """Mimics tqdm progress bar using the yield operator."""
    total = len(lst)
    try:
        term_width = os.get_terminal_size().columns
    except OSError:
        term_width = 80
    # Reserve space for: "100%|" + "|" + " X/X"
    bar_overhead = len(f"100%|") + len(f"| {total}/{total}")
    bar_width = term_width - bar_overhead
 
    for i, item in enumerate(lst):
        filled = int(bar_width * (i + 1) / total)
        bar = "=" * filled + ">" if filled < bar_width else "=" * bar_width
        bar = bar.ljust(bar_width)
        percent = int(100 * (i + 1) / total)
        progress = f"\r{percent}%|{bar}| {i + 1}/{total}"
        sys.stdout.write(progress)
        sys.stdout.flush()
        yield item
    return
