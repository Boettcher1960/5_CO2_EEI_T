"""Hansen-style ERA5 temperature and SON seasonal-mean plot."""

from config import frame8
from temp import temp_era5_frame5


def hansen_era5_frame8():
    """Plot the 365-day ERA5 mean with brown SON seasonal-mean markers."""
    temp_era5_frame5(
        rolling_window=frame8,
        average_color="blue",
        son_seasonal_means=True,
        frame_number=8,
    )
