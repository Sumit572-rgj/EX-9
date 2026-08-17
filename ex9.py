import matplotlib.pyplot as plt

def first_fit(items, capacity=1.0):
    bins = []  # Each bin stores remaining space
    bin_contents = []
    for item in items:
        placed = False
        for i, space in enumerate(bins):
            if space >= item:
                bins[i] -= item
                bin_contents[i].append(item)
                placed = True
                break
        if not placed:
            bins.append(capacity - item)
            bin_contents.append([item])
    return bin_contents

def first_fit_decreasing(items, capacity=1.0):
    return first_fit(sorted(items, reverse=True), capacity)

def best_fit_decreasing(items, capacity=1.0):
    sorted_items = sorted(items, reverse=True)
    bins = []
    bin_contents = []
    for item in sorted_items:
        best_idx = -1
        best_space = float('inf')
        for i, space in enumerate(bins):
            if space >= item and space - item < best_space:
                best_space = space - item
                best_idx = i
        if best_idx >= 0:
            bins[best_idx] -= item
            bin_contents[best_idx].append(item)
        else:
            bins.append(capacity - item)
            bin_contents.append([item])
    return bin_contents

def display_bins(label, bins, capacity=1.0):
    print(f'\n{label}: {len(bins)} bins')
    for i, b in enumerate(bins, 1):
        used = sum(b)
        bar = '#' * int(used * 20 / capacity)  # scale bar to capacity
        print(f'  Bin {i}: {[round(x,1) for x in b]} | Used: {used:.1f} '
              f'[{bar:<20}]')

def plot_bins(label, bins, capacity=1.0):
    fig, ax = plt.subplots()
    for i, b in enumerate(bins):
        bottom = 0
        for item in b:
            ax.bar(i, item, bottom=bottom, width=0.5, label=f"{item:.1f}" if i==0 else "")
            bottom += item
    ax.set_xticks(range(len(bins)))
    ax.set_xticklabels([f"Bin {i+1}" for i in range(len(bins))])
    ax.set_ylim(0, capacity)
    ax.set_ylabel("Capacity")
    ax.set_title(label)
    ax.legend(title="Items", bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.show()

# --- Example run ---
items = [0.5, 0.7, 0.3, 0.9, 0.2, 0.6, 0.8, 0.4, 0.1, 0.5]
capacity = 1.0
lower_bound = -(-sum(items) // capacity)  # Ceiling division

print(f'Items: {items}')
print(f'Capacity: {capacity}')
print(f'Sum of items: {sum(items)}')
print(f'Lower bound on bins: {int(lower_bound)}')

ff_bins  = first_fit(items, capacity)
ffd_bins = first_fit_decreasing(items, capacity)
bfd_bins = best_fit_decreasing(items, capacity)

display_bins('First Fit (FF)', ff_bins, capacity)
display_bins('First Fit Decreasing (FFD)', ffd_bins, capacity)
display_bins('Best Fit Decreasing (BFD)', bfd_bins, capacity)

# --- Graphs ---
plot_bins('First Fit (FF)', ff_bins, capacity)
plot_bins('First Fit Decreasing (FFD)', ffd_bins, capacity)
plot_bins('Best Fit Decreasing (BFD)', bfd_bins, capacity)
