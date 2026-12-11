# Detector readout controls

The Focus Center pixel count, pixel pitch, and number of detector conversions are separate design choices. Compare them on the same physical field. A smaller output does not establish lower detector power or lower read noise.

| Readout | What changes | Required control |
|---|---|---|
| Hardware ROI | Number of detector rows or columns converted, if the sensor supports it | Measure which conversions are skipped, readout latency, and noise after switching |
| Digital crop | Bytes and compute after readout | Use as the same-optics baseline for science information and total readout cost |
| Charge-domain binning | Coarser spatial channels and potentially one read noise contribution per bin | Measure gain, full well, charge transfer, actual noise, and the curvature information lost by binning |
| Digital binning | Coarser output after fine pixels were separately converted | Compare with charge-domain binning at the same angular bins and number of exposures |

For four pixels with independent equal RMS read noise, their digital sum has four times the individual read variance. If an ideal charge-domain sum truly incurs only one read at the same gain and noise, its variance contribution is one times the individual value. In both cases the photon shot variance is the sum of the expected counts. These statements require independent reads and do not assume any particular detector supports the ideal charge-domain behavior. Coarser bins can also discard curvature and pointing information, so evaluate their photon and noise trade together.

Use the [read-noise lower bound](../results/crop/C04-read-noise-bound-001.json) as a first control, then inject saturation, read correlations and drift into a detector-specific comparison. Track acquisition, reference, and science streams independently.

The [binning control](../results/crop/C04-binning-control-001.json) groups 2 × 2 pixels on the same field. In the 16 × 16, ±0.475-wave example with 100,000 incident photons and 3-electron RMS read noise, one read per plane gives mean-information bounds of 6.38, 5.27, and 5.44 waves⁻² per input photon for fine readout, digital bins, and ideal charge bins respectively. At 100 reads per plane the values are 3.31, 2.80, and 3.85. Thus ideal pre-read binning reverses the ranking when read noise is large enough in this model, while digital binning discards spatial detail after paying the fine-pixel noise cost. Compare on physical hardware before treating that reversal as achievable.
