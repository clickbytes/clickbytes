"""Exploratory aperture sensitivity of the archived SDSS oxygen contrast.

Run next to galaktyki.csv.gz with Python, pandas and numpy. All differences
are the weighted mean in shell 4 minus the weighted mean in shell 1 (dex).
"""
from pathlib import Path

import numpy as np
import pandas as pd


def shared(frame, keys):
    sizes = frame.groupby(keys + ["shell"]).size().unstack(fill_value=0)
    selected = sizes.index[sizes.min(axis=1) >= 30].to_frame(index=False)
    return frame.merge(selected, on=keys, validate="many_to_one")


def contrast(frame, keys):
    groups = frame.groupby(keys + ["shell"]).oxygen.agg(["size", "mean"])
    sizes = groups["size"].unstack()
    weights = sizes.sum(axis=1) / sizes.to_numpy().sum()
    means = groups["mean"].unstack().T @ weights
    return means.loc[4] - means.loc[1]


def main():
    pop = ["mass_bin", "d4000_bin"]
    cols = ["shell", "petror50_r", "lgm_tot_p50", "d4000", "oxygen"]
    data = pd.read_csv(Path(__file__).with_name("galaktyki.csv.gz"), usecols=cols)
    data["mass_bin"] = np.floor(4 * data.lgm_tot_p50).astype(int)
    data["d4000_bin"] = np.floor(10 * data.d4000).astype(int)
    data["radius_ratio"] = 1.5 / data.petror50_r
    sample = shared(data, pop)
    weights = sample.groupby(pop).size() / len(sample)
    for shell, part in sample.groupby("shell"):
        part = part.sort_values("radius_ratio")
        n = part.groupby(pop).oxygen.transform("size")
        w = weights.reindex(pd.MultiIndex.from_frame(part[pop])).to_numpy() / n.to_numpy()
        assert np.isclose(w.sum(), 1)
        median = part.radius_ratio.iloc[np.searchsorted(w.cumsum(), .5)]
        retained = len(part) / (data.shell == shell).sum()
        print(f"shell={shell} retained={retained:.2%} weighted_median_radius_ratio={median:.4f}")
    for width in (.20, .25):
        trial = sample.assign(aperture_bin=np.floor(sample.radius_ratio / width).astype(int))
        keys = pop + ["aperture_bin"]
        common = shared(trial, keys)
        print(f"bin_width={width} galaxies_per_shell={common.groupby('shell').size().tolist()} "
              f"shared_classes={common.groupby(keys).ngroups} "
              f"same_support_mass_D4000_dex={contrast(common, pop):.5f} "
              f"same_support_with_aperture_dex={contrast(common, keys):.5f}")


if __name__ == "__main__":
    main()
