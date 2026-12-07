# SSAF-T reproducibility

The scripts that reproduce the figure panels of the SSAF-T paper. One directory per
section, plus `_common/` for the helpers they share. They read the output of an SSAF-T
run and the files the original authors published, and write panels and tables; they
contain no method code of their own.

The method lives elsewhere: [**SSAF-T**](https://github.com/pnucolab/SSAF-T) is the
segmentation-free spatial pipeline and the `ssaft` package, and
[**CeLLMan**](https://github.com/pnucolab/CeLLMan) is the agentic annotation component.
Install `ssaft` from the SSAF-T repository before running anything here.

