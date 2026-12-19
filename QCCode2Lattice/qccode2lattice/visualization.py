"""Optional plotting and plain-text comparison helpers."""
def compare_rows(rows, headers=None):
    headers=headers or [f"run {i+1}" for i in range(len(rows))]
    return [{"run":name,**dict(row)} for name,row in zip(headers,rows)]

def plot_length_distribution(lengths, *, ax=None):
    try: import matplotlib.pyplot as plt
    except ImportError as exc: raise ImportError("install matplotlib to plot") from exc
    if ax is None: _,ax=plt.subplots()
    ax.hist(lengths,bins="auto"); ax.set_xlabel("Vector length"); ax.set_ylabel("Count")
    return ax
