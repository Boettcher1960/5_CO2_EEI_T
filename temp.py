# ceres.py

import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.ticker import MultipleLocator
import pandas as pd
import numpy as np
import os
import sys
import ssl
import certifi
from urllib.request import urlopen
# from colorama import init, Style

# Import modules
from main import *
from main import main_save_file
from main import save_png5

from config import *
from data_processing import *
from models import *
from plotting import *
from text import *
from Rovang import *

#    frame2 line 40
#    frame5 line 293
#    frame6 line 1137
#    not_used_convert_ceres_to_csv(input_file, output_file): line 1609








###########################################################################
#    frame2 line 40
###########################################################################
# figure_number = 5 # write figure 9 and use the 48 month averaging
###########################################################################
def temp_era5_frame2():
    """Plot ERA5 temperature averages with linear and quadratic trends to 2055."""
    # input_path = "work/_48_era5_in.csv"
    input_path = "temp/era5.csv"
    # input_path = "work/_68_out.csv"
    output_path = "temp/frame2_era5_temperature_quadratic_trend.png"
    # frame2.3 read CSV and validate columns
    data = pd.read_csv(input_path)
    required_columns = {"date", "T_average"}
    #required_columns = {"date", "temp_average"}
    missing_columns = required_columns.difference(data.columns)
    # frame2.4 raise error if required columns are missing
    if missing_columns:
        raise ValueError(
            f"{input_path} is missing required columns: {', '.join(sorted(missing_columns))}"
        )
    # frame2.5 process data: convert types, drop NaNs, and sort by date
    data = data.loc[:, ["date", "T_average"]].copy()
    # frame2.6 convert date to datetime and temp_average to numeric, raising errors for invalid entries
    data["date"] = pd.to_datetime(data["date"], errors="raise")
    # frame2.7 convert temp_average to numeric, raising errors for invalid entries
    data["T_average"] = pd.to_numeric(data["T_average"], errors="raise")
    # frame2.8 drop rows with missing values and sort by date
    data = data.dropna(subset=["date", "T_average"]).sort_values("date")
    if data.empty:
        raise ValueError(f"{input_path} has no valid date/temp_average rows")
    # frame2.9 Filter data for fitting and plotting and ensure enough points for both fits.
    plot_data = data.loc[data["date"] >= "2000-01-01"].copy()
    if len(plot_data) < 3:
        raise ValueError("At least three valid observations since 2000 are required for the fits")
    # frame2.10 calculate decimal year for quadratic fitting
    plot_data["decimal_year"] = (
        plot_data["date"].dt.year
        + (plot_data["date"].dt.dayofyear - 1)
        / np.where(plot_data["date"].dt.is_leap_year, 366, 365)
    )
    # frame2.11 Fit quadratic and linear trends to the observed post-2000 data.
    x = plot_data["decimal_year"] - 2000
    coefficients = np.polyfit(x, plot_data["T_average"], 2)
    trend = np.polyval(coefficients, x)
    linear_coefficients = np.polyfit(x, plot_data["T_average"], 1)
    linear_trend = np.polyval(linear_coefficients, x)

    # frame2.12 Calculate R² for both fits using the same observed values.
    residual_sum_squares = np.sum((plot_data["T_average"] - trend) ** 2)
    linear_residual_sum_squares = np.sum(
        (plot_data["T_average"] - linear_trend) ** 2
    )
    total_sum_squares = np.sum(
        (plot_data["T_average"] - plot_data["T_average"].mean()) ** 2
    )
    if total_sum_squares > 0:
        r_squared = 1 - residual_sum_squares / total_sum_squares
        linear_r_squared = 1 - linear_residual_sum_squares / total_sum_squares
    else:
        r_squared = linear_r_squared = float("nan")

    # frame2.13 Evaluate both fitted curves monthly through the requested final year.
    # x_frame5_max = 2055 
    forecast_dates = pd.date_range("2000-01-01", f"{x_frame5_max}-12-01", freq="MS")
    forecast_decimal_year = (
        forecast_dates.year
        + (forecast_dates.dayofyear - 1)
        / np.where(forecast_dates.is_leap_year, 366, 365)
    )
    forecast_x = forecast_decimal_year - 2000
    quadratic_forecast = np.polyval(coefficients, forecast_x)
    linear_forecast = np.polyval(linear_coefficients, forecast_x)

    # frame2.14 Get the latest observation and define the reference benchmark.
    latest = plot_data.iloc[-1]
    benchmark = 1.5
    fig, ax = plt.subplots(figsize=(13, 7))
    # frame2.15 Plot observed ERA5 values and both fitted trends.
    ax.plot(
        plot_data["date"],
        plot_data["T_average"],
        color="#b22222",
        linewidth=2,
        label="ERA5 temp_average",
    )
    ax.plot(
        forecast_dates,
        quadratic_forecast,
        color="#1f4e79",
        linestyle=":",
        linewidth=2.5,
        label=f"Quadratic fit (through {x_frame5_max})",
    )
    ax.plot(
        forecast_dates,
        linear_forecast,
        color="#228B22",
        linestyle="--",
        linewidth=2.5,
        label=f"Linear fit (through {x_frame5_max})",
    )
    # frame2.16 Add the 1.5 °C benchmark and mark the latest observation.
    ax.axhline(
        benchmark,
        color="black",
        linestyle="--",
        linewidth=1.5,
        label="1.5 °C is above the planetary boundary",
    )
    ax.scatter(latest["date"], latest["T_average"], color="#b22222", zorder=3)

    # frame2.17 Display both fit equations and their R² values with the latest observation.
    ax.text(
        0.02, 0.84,
        (
            f"https://sites.ecmwf.int/data/climatepulse/data/series/era5_daily_series_2t_global.csv  \n"
            f"https://github.com/Boettcher1960/5_CO2_EEI_T      version  {v} \n"
            f"\n"
            f"T = {coefficients[0]:.6f}(year - 2000)^2 "
            f"{coefficients[1]:+.6f}(year - 2000) {coefficients[2]:+.6f} °C\n"
            f"Quadratic R² = {r_squared:.4f}\n"
            f"T = {linear_coefficients[0]:.6f}(year - 2000) "
            f"{linear_coefficients[1]:+.6f} °C\n"
            f"Linear R² = {linear_r_squared:.4f}\n"
            f"Latest: {latest['T_average']:.3f} °C ({latest['date']:%Y-%m-%d})"
        ),
        transform=ax.transAxes,
        va="top",
        bbox={"facecolor": "white", "alpha": 0.85, "edgecolor": "none"},
    )
    # frame2.18 Set axis labels, include projected values in y-limits, and end x-axis in 2055.
    # ax.set_title("The ERA5 temperature -4 years rolling average- is above the planetary boundary of 1.5 °C", fontsize=16)
    # frame2.40 Build the headline with the averaging period and displayed year range.
    ###############################################################
    # frame2.40 print the headline  with the averaging period and displayed year range.
    #    temp_era5_frame5
    #   frame_headline = "Figure 27-11 a plot with ERA5 Temperature and some fits"
    if figure_number > 0:
       headline = (
            f"Figure {figure_number}: ERA5 quadratic and linear fit "
            f"   years {x_frame5_min} to {x_frame5_max}"  )
    elif frame_headline != "0":
       headline =  frame_headline
    elif frame_id_all > 11:   # frame_id_all = 12 # write frame number on left upper corner
         headline = (  f"Frame2: ERA5 quadratic and linear fit  "
                                  f"   years {x_frame5_min} to {x_frame5_max}"   )
    else:
       headline = (  f"ERA5 quadratic and linear fit  "
                   f"   years {x_frame5_min} to {x_frame5_max}"   )
    # frame2.41 Specify the desired distance from the figure's top edge in points.
    headline_margin_points = 30
    # frame2.42 Convert figure height from inches to points for positioning.
    figure_height_points = fig.get_figheight() * 72
    # frame2.43 Add the headline before layout so its final position can be measured.
    headline_artist = fig.suptitle(
            headline,
            fontsize=20,
            y=1 - headline_margin_points / figure_height_points,
            va="top",
        )

    # frame2.50 Set axis labels, include projected values in y-limits, and end x-axis in 2055.
    ax.set_xlabel("Date")
    ax.set_ylabel("Temperature anomaly (°C)")
    # frame2.51 Set y-limits to include the minimum and maximum of observed and projected values, as well as the benchmark.
    ax.set_ylim(
        min(float(plot_data["T_average"].min()), benchmark, float(quadratic_forecast.min()), float(linear_forecast.min())) - 0.05,
        max(float(plot_data["T_average"].max()), benchmark, float(quadratic_forecast.max()), float(linear_forecast.max())) + 0.05,
    )

    # frame2.52 Set x-limits to start from the earliest observed date and end at December 31 of the specified final year.
    ax.set_xlim(plot_data["date"].min(), pd.Timestamp(year=x_frame5_max, month=12, day=31))
    # frame2.53 Format the x-axis to show years and set major ticks every 5 years.
    ax.grid(True, alpha=0.3)
    # frame2.54 Format the x-axis to show years and set major ticks every 5 years.
    renderer = fig.canvas.get_renderer()
    # frame2.63 Measure the headline's top margin in points.
    headline_bbox = headline_artist.get_window_extent(renderer)
    top_margin_points = (fig.bbox.y1 - headline_bbox.y1) * 72 / fig.dpi
    # frame2.64 Adjust the headline to the requested top margin.
    headline_artist.set_y(
        headline_artist.get_position()[1]
        + (top_margin_points - headline_margin_points) / figure_height_points
    )
    # frame2.65 Re-render after moving the headline to refresh its measured bounds.
    fig.canvas.draw()
    headline_bbox = headline_artist.get_window_extent(fig.canvas.get_renderer())
    # frame2.66 Convert the requested headline-to-plot gap from points to pixels.
    gap_pixels = headline_margin_points * fig.dpi / 72
    # frame2.67 Calculate the plot area's top edge below the headline and gap.
    plot_top = (
        headline_bbox.y0 - gap_pixels - fig.bbox.y0
    ) / fig.bbox.height
    # frame2.68 Read the current axes rectangle before changing its height.

    axes_position = ax.get_position()
    # frame2.69 Keep the axes width and bottom while moving its top below the headline.
    ax.set_position(
        (
            axes_position.x0,
            axes_position.y0,
            axes_position.width,
            plot_top - axes_position.y0,
        )
    )
   
    # frame2.71 Save the figure to the specified output path with high resolution and tight layout.
    ax.legend(loc="upper left", bbox_to_anchor=(0, 0.68))
    # frame2.72 Rotate x-axis labels for better readability and adjust layout.
    fig.autofmt_xdate()
    # frame2.73 Use tight layout to minimize whitespace and ensure all elements fit within the figure.
    fig.tight_layout()
    # frame2.74 Save the figure to the specified output path with high resolution and tight layout.
    dir1 =  f"temp/" 
    filename = "frame2_era5_temp.png"
    if frame_save > 2:
       output_path = save_root + dir1 + filename
       fig.savefig(output_path, dpi=300, bbox_inches="tight")
    # frame2.75 Save the figure to the desktop.
    if frame_save > 3: # save figure_5_EEI.png to desktop
       # filename = "figure_5_EEI"
       path2 = f"/Users/thomasboettcher/Desktop/figure_5_EEI"
       fig.savefig(path2, dpi=300, bbox_inches="tight")
    # frame2.76 Save the figure to the main save file if specified.
    if frame_save > 13:
       output_path = dir1 + filename
       fig.savefig(output_path, dpi=300, bbox_inches="tight")
    # 
    if print_debug > 9:
        print(f"ceres_1046: {frame_save}save  {save_root} to {dir1}  {filename}   main_save_file "  )
    # fig.savefig(output_path, dpi=300, bbox_inches="tight")
    
    # frame2.79 Print both fitted equations and R² values to the console.
    print(
        "ceres716: Quadratic fit since 2000: "
        f"T = {coefficients[0]:.9f}(year - 2000)^2 "
        f"{coefficients[1]:+.9f}(year - 2000) {coefficients[2]:+.9f}; "
        f"R² = {r_squared:.6f}"
    )
    print(
        "ceres: Linear fit since 2000: "
        f"T = {linear_coefficients[0]:.9f}(year - 2000) "
        f"{linear_coefficients[1]:+.9f}; "
        f"R² = {linear_r_squared:.6f}"
    )
    print(f"ceres729: Saved ERA5 temperature visualization to {output_path}")
     # frame2.80 Show the plot and close the figure to free memory.
    plt.show()
     # frame2.81 Close the figure to free memory.
    plt.close(fig)
    # end frame 2




###########################################################################
#     frame5  line 293
###########################################################################
# frame5 = 0  #  365, 720, 1095, 1461,  24  1826 3650  # https://sites.ecmwf.int/data/climatepulse/data/series/era5_daily_series_2t_global.csv
# frame5_offset = 0.91 # 0.91 ClimateCasino @leonsimons.com 0.90 Zeke, Rahmstorf..Niko Freudsheim apply its 0.88 °C offset.
# frame5_days_linear_fit = 250 # 10 years 3652, 1461, 1095, 720, 365,   1826
# frame5 = 4 # 1=create ERA5 trailing 365-day temperature figure
# figure_number = 5 # write figure 9 and use the 48 month averaging
###########################################################################
# frame5.2 temp_era5_frame5
#  frame5 = 1461 # 1461, 1095, 720, 365, 24  1826   # https://sites.ecmwf.int/data/climatepulse/data/series/era5_daily_series_2t_global.csv
def temp_era5_frame5():
    """Fetch ERA5 data, calculate its rolling average and trends, then plot/export."""
    source_url = (
        "https://sites.ecmwf.int/data/climatepulse/data/series/"
        "era5_daily_series_2t_global.csv"
    )
    output_csv = "temp/era5.csv"
    output_plot = "temp/figure5_era5_temperature.png"
    # output_plot2 = "temp/figure6_era5.png"
    # x_frame5_min = 2000 from config.py
    # x_frame5_max = 2050
    # frame5.10 consider 1461 days consider 4 years
    rolling_rows = frame5

    # frame5.11 error 501
    if not isinstance(rolling_rows, int) or rolling_rows < 1:
        raise ValueError(f"error 501 frame5 must be a positive integer; got {rolling_rows!r}")

    # frame5.13 The source has descriptive comment lines before the CSV header.
    tls_context = ssl.create_default_context(cafile=certifi.where())
    # frame5.14 open the file sites.ecmwf.int/data/climatepulse/data/series/
    # frame5.15               copy the contents to data field
    with urlopen(source_url, context=tls_context, timeout=30) as response:
        data = pd.read_csv(response, comment="#")
    # frame5.16 read all columns
    required_columns = {"date", "2t", "clim_91-20", "ano_91-20"}

    missing_columns = required_columns.difference(data.columns)
    # frame5.18 error 2 if one column is missing
    if missing_columns:
        raise ValueError(
            f"error 502 ERA5 source is missing required columns: {', '.join(sorted(missing_columns))}"
        )
    # frame5.20 copy data to
    data = data.loc[:, ["date", "2t", "clim_91-20", "ano_91-20"]].copy()
    data["date"] = pd.to_datetime(data["date"], errors="raise")
    # frame5.22 sort the data field
    for column in ("2t", "clim_91-20", "ano_91-20"):
        data[column] = pd.to_numeric(data[column], errors="raise")
    data = (
        data.dropna(subset=["date", "2t", "clim_91-20", "ano_91-20"])
        .sort_values("date")
        .reset_index(drop=True)
    )
    # frame5.25 error 503
    if data.empty:
        raise ValueError("error 503 ERA5 source contains no valid daily temperature records")

    day_numbers = data["date"].dt.dayofyear.to_numpy(dtype=float)
    leap_years = data["date"].dt.is_leap_year.to_numpy()
    months = data["date"].dt.month.to_numpy()
    days = data["date"].dt.day.to_numpy()
    day_numbers[leap_years & (months > 2)] -= 1
    day_numbers[leap_years & (months == 2) & (days == 29)] -= 0.5
    data["daily_offset"] = daily_temperature_offset(day_numbers)
    data["temperature"] = data["ano_91-20"] + data["daily_offset"]

    # frame5.26 interface the lastest date
    latest_era5_date = data["date"].max()
    # temp_last_1_day = data["date"].max()
    # frame5.27 interface the latest temperature value
    latest_era5_temp = data["temperature"].iloc[-1]
    last_14_days = data.tail(14).copy()
    temp_last_10_days = data["temperature"].tail(10).mean()
    temp_last_30_days = data["temperature"].tail(30).mean()
    temp_last_90_days = data["temperature"].tail(90).mean()
    temp_last_180_days = data["temperature"].tail(180).mean()
    temp_last_365_days = data["temperature"].tail(365).mean()
    # frame5.28 leap year has 366 days
    days_in_year = np.where(data["date"].dt.is_leap_year, 366, 365)
    # frame5.29 digital year
    data["digital_date"] = (
        data["date"].dt.year + data["date"].dt.dayofyear / days_in_year
    )
    # frame5.30 Calculate the backward rolling average
    # frame5.31 use daily temperatures with the seasonal offset applied
    # frame5.32 result is stored in column T_average
    data["T_average"] = data["temperature"].rolling(
        window=rolling_rows, # 4 years rolling average
        min_periods=rolling_rows,
    ).mean()
    # frame5.33 copy column "T_average" to column "T_average" 
    data["temp_average"] = data["T_average"]
    if (
        not isinstance(frame5_days_linear_fit, int)
        or frame5_days_linear_fit < 2
    ):
        raise ValueError(
            "frame5_days_linear_fit must be an integer of at least 2; "
            f"got {frame5_days_linear_fit!r}"
        )
    # frame5.35
    linear_fit2_data = data.loc[data["temp_average"].notna()].tail(
        frame5_days_linear_fit
    )
    # frame5.36 Error_506
    if len(linear_fit2_data) < 2:
        raise ValueError(
            "Error_506: At least two valid rolling-average rows are required for "
            f"linear fit2; got {len(linear_fit2_data)}"
        )
    # frame5.37
    linear_fit2_x = linear_fit2_data["digital_date"] - x_frame5_min
    # frame5.38
    linear_fit2_coefficients = np.polyfit(
        linear_fit2_x, linear_fit2_data["temp_average"], 1
    )
    # frame5.40 calculate the decadial temperature change
    temp_linear2_decade = float(linear_fit2_coefficients[0] * 10)
    # frame5.41
    linear_fit2_year_coefficients = np.array(
        [
            linear_fit2_coefficients[0],
            linear_fit2_coefficients[1]
            - linear_fit2_coefficients[0] * x_frame5_min,
        ]
    )
    # frame5.43
    linear_fit2_crossing_year = (
        x_frame5_min
        + (2.0 - linear_fit2_coefficients[1]) / linear_fit2_coefficients[0]
        if linear_fit2_coefficients[0] > 0
        else float("nan")
    )
    # frame5.45
    latest_era5_digital_year = data["digital_date"].iloc[-1]
    # frame5.46
    year_pass_2C_linear2 = (
        float(linear_fit2_crossing_year)
        if linear_fit2_crossing_year > latest_era5_digital_year
        else float("nan")
    )
    # frame5.47
    linear_fit2_values = np.polyval(
        linear_fit2_coefficients, linear_fit2_x
    )
    # frame5.48
    linear_fit2_total_sum_squares = np.sum(
        (linear_fit2_data["temp_average"] - linear_fit2_data["temp_average"].mean()) ** 2
    )
    # frame5.50
    linear_fit2_r_squared = (
        1
        - np.sum((linear_fit2_data["temp_average"] - linear_fit2_values) ** 2)
        / linear_fit2_total_sum_squares
        if linear_fit2_total_sum_squares > 0
        else float("nan")
    )

    # frame5.54  Fit only valid smoothed observations within the requested fitting period.
    fit_data = data.loc[
        data["date"].between(
            pd.Timestamp(year=x_frame5_min, month=1, day=1),
            pd.Timestamp(year=x_frame5_max, month=12, day=31),
        )
        & data["temp_average"].notna()
    ].copy()
    # frame5.58 error 507
    if len(fit_data) < 3:
        raise ValueError(
            f"error 507 At least three valid {rolling_rows}-row averages from "
            f"{x_frame5_min} through {x_frame5_max} are required for fitting"
        )
    # frame5.60 length of data rows
    fit_x = fit_data["digital_date"] - x_frame5_min
    # frame5.61 quadratic_coefficients
    quadratic_coefficients = np.polyfit(fit_x, fit_data["temp_average"], 2)
    # frame5.65 Find the first upward 2°C crossing after the latest observation.
    threshold_roots = np.roots(
        [
            quadratic_coefficients[0],
            quadratic_coefficients[1],
            quadratic_coefficients[2] - 2.0,
        ]
    )
    # frame5.66
    latest_fit_x = data["digital_date"].iloc[-1] - x_frame5_min
    # frame5.67
    future_upward_roots = [
        root.real
        for root in threshold_roots
        if np.isclose(root.imag, 0)
        and root.real > latest_fit_x
        and 2 * quadratic_coefficients[0] * root.real
        + quadratic_coefficients[1] > 0
    ]
    # frame5.68
    year_pass_2C_quadratic = (
        float(min(future_upward_roots) + x_frame5_min)
        if future_upward_roots
        else float("nan")
    )
    # frame5.70
    threshold_roots_1C7 = np.roots(
        [
            quadratic_coefficients[0],
            quadratic_coefficients[1],
            quadratic_coefficients[2] - 1.7,
        ]
    )
    # frame5.72
    future_upward_roots_1C7 = [
        root.real
        for root in threshold_roots_1C7
        if np.isclose(root.imag, 0)
        and root.real > latest_fit_x
        and 2 * quadratic_coefficients[0] * root.real
        + quadratic_coefficients[1] > 0
    ]
    # frame5.74
    year_pass_1C7_quadratic = (
        float(min(future_upward_roots_1C7) + x_frame5_min)
        if future_upward_roots_1C7
        else float("nan")
    )
    # frame5.76
    threshold_roots_2C5 = np.roots(
        [
            quadratic_coefficients[0],
            quadratic_coefficients[1],
            quadratic_coefficients[2] - 2.5,
        ]
    )
    # frame5.78
    future_upward_roots_2C5 = [
        root.real
        for root in threshold_roots_2C5
        if np.isclose(root.imag, 0)
        and root.real > latest_fit_x
        and 2 * quadratic_coefficients[0] * root.real
        + quadratic_coefficients[1] > 0
    ]
    # frame5.80
    year_pass_2C5_quadratic = (
        float(min(future_upward_roots_2C5) + x_frame5_min)
        if future_upward_roots_2C5
        else float("nan")
    )
    # frame5.82 linear_coefficients
    linear_coefficients = np.polyfit(fit_x, fit_data["temp_average"], 1)
    # frame5.83
    linear_year_coefficients = np.array(
        [
            linear_coefficients[0],
            linear_coefficients[1] - linear_coefficients[0] * x_frame5_min,
        ]
    )
    # frame5.85
    quadratic_year_coefficients = np.array(
        [
            quadratic_coefficients[0],
            quadratic_coefficients[1]
            - 2 * quadratic_coefficients[0] * x_frame5_min,
            quadratic_coefficients[0] * x_frame5_min**2
            - quadratic_coefficients[1] * x_frame5_min
            + quadratic_coefficients[2],
        ]
    )
    # frame5.87
    linear_crossing_year = (
        x_frame5_min + (2.0 - linear_coefficients[1]) / linear_coefficients[0]
        if linear_coefficients[0] > 0
        else float("nan")
    )
    # frame5.88
    year_pass_2C_linear = (
        float(linear_crossing_year)
        if linear_crossing_year > latest_era5_digital_year
        else float("nan")
    )
    # frame5.90 
    quadratic_fit = np.polyval(quadratic_coefficients, fit_x)
    # frame5.94
    linear_fit = np.polyval(linear_coefficients, fit_x)
    # frame5.95
    total_sum_squares = np.sum(
        (fit_data["temp_average"] - fit_data["temp_average"].mean()) ** 2
    )
    # frame5.97
    if total_sum_squares > 0:
        quadratic_r_squared = 1 - np.sum(
            (fit_data["temp_average"] - quadratic_fit) ** 2
        ) / total_sum_squares
        linear_r_squared = 1 - np.sum(
            (fit_data["temp_average"] - linear_fit) ** 2
        ) / total_sum_squares
    else:
        quadratic_r_squared = linear_r_squared = float("nan")

    # frame5.100 Save the source series and fitted values using the requested column order.
    output_data = data.loc[
        :, ["digital_date", "date", "2t", "clim_91-20", "ano_91-20"]
    ].copy()
    # frame5.103 Export the moving average of the ERA5 anomaly column.
    output_data["T_average"] = data["T_average"]
    # frame5.105
    output_data["linear_fit"] = np.nan
    # frame5.106
    output_data["quadratic_fit"] = np.nan
    # frame5.107
    all_fit_x = data["digital_date"] - x_frame5_min
    # frame5.108
    fit_rows = data["date"] >= pd.Timestamp(year=x_frame5_min, month=1, day=1)
    # frame5.110
    output_data.loc[fit_rows, "linear_fit"] = np.polyval(
        linear_coefficients, all_fit_x.loc[fit_rows]
    )
    # frame5.111
    output_data.loc[fit_rows, "quadratic_fit"] = np.polyval(
        quadratic_coefficients, all_fit_x.loc[fit_rows]
    )
    

    # frame5.115 Extend both fitted curves monthly to the requested end year.
    forecast_dates = pd.date_range(
        f"{x_frame5_min}-01-01", f"{x_frame5_max}-12-01", freq="MS"
    )
    # frame5.116 
    forecast_decimal_year = (
        forecast_dates.year
        + forecast_dates.dayofyear
        / np.where(forecast_dates.is_leap_year, 366, 365)
    )
    # frame5.118
    forecast_x = forecast_decimal_year - x_frame5_min
    # frame5.119
    forecast_quadratic_fit = np.polyval(quadratic_coefficients, forecast_x)
    # frame5.120
    forecast_linear_fit = np.polyval(linear_coefficients, forecast_x)
    # frame5.121
    forecast_fit2_mask = forecast_dates >= linear_fit2_data["date"].iloc[0]
    # frame5.122
    forecast_linear_fit2 = np.polyval(
        linear_fit2_coefficients, forecast_x[forecast_fit2_mask]
    )
    # frame5.123
    plot_data = data.loc[
        data["date"].between(
            pd.Timestamp(year=x_frame5_min, month=1, day=1),
            pd.Timestamp(year=x_frame5_max, month=12, day=31),
        )
        & data["temp_average"].notna()
    ]
    # frame5.125
    average_plot_data = data.loc[data["T_average"].notna()]
    
    #######################################################
    # frame5.126  size of the figure 13 inch wide  7 inch high
    ########################################################
    fig, ax = plt.subplots(figsize=(13, 7))
    c501 = "#AA060EC9"
    # frame5.127 upper legend  line1 and text for red curve 1
    ax.plot(
        average_plot_data["date"],
        average_plot_data["T_average"],
        color=c501,
        linewidth=3, # for curve and legend
        label=f"Temperature moving average {rolling_rows} ",
    )
    #######################################################
    # frame5.130  plot the last 14 days 
    c502 = "#DD14C9CB"
    if frame5_modus < 2012:
       ax.scatter(
        last_14_days["date"],
        last_14_days["temperature"],
        color=c502,    # color="red"
        marker="o",
        zorder=5,
        label="Temperature the last 14 days",
    )

    # frame5.132  upper legend  line2 and text for purple quadratic_fit
    ax.plot(
        forecast_dates,
        forecast_quadratic_fit,
        color="purple",
        linestyle="--", # dashed
        linewidth=2.5,
        label=f"Quadratic fit3 since {x_frame5_min}",
    )
    # frame5.133  upper legend  line3 and text for green linear_fit
    ax.plot(
        forecast_dates,
        forecast_linear_fit,
        color="#228B22",
        linestyle="--",
        linewidth=2.5,
        label=f"Linear fit1 since {x_frame5_min}",
    )

    # frame5.134  upper legend  line4 and text for orange linear_fit2
    ax.plot(
        forecast_dates[forecast_fit2_mask],
        forecast_linear_fit2,
        color="orange",
        linestyle=":",
        linewidth=2.5,
        label=f"Linear fit2 last {frame5_days_linear_fit} days",
    )

    ########################################
    # frame5.141  purple quadratic_fit box1 text 0.1 
    quadratic_formula = (
        #f"T = {quadratic_year_coefficients[0]:.5f} * year² "
        #f"{quadratic_year_coefficients[1]:+.1f} * year "
        #f"{quadratic_year_coefficients[2]:+.1f} °C\n"
        # f"Quadratic fit   R² = {quadratic_r_squared:.4f}"
        f"Quadratic fit3 uses all ERA5 data since {x_frame5_min}."
        f"\n"
        f"Quadratic fit3 enters Hothouse 2°C in the year {year_pass_2C_quadratic:.1f}"
    )
    # frame5.144   purple quadratic_fit box1 plot
    ax.text(
        0.55,  # x   0....1 right  
        0.1,  # y   0....1 top    0.55
        quadratic_formula,
        transform=ax.transAxes,
        fontsize=12,
        va="top",
        color="purple",
        bbox={
            "facecolor": "white",
            "alpha": 0.9,
            "edgecolor": "purple",
            "boxstyle": "round,pad=0.4",
            "linestyle": "--",      # <-- dashed border
            "linewidth": 1.5,        # optional: thicker border
        },
    )

    ########################################
    # frame5.151  green linear_formula box2 text
    linear_formula = (
        #f"T = {linear_year_coefficients[0]:.4f} * year "
        #f"{linear_year_coefficients[1]:+.1f} °C     R² = {linear_r_squared:.4f}\n"
        f"Linear fit1 uses all ERA5 data since {x_frame5_min}."
        f"\n"
        f"Linear fit1 breaches 2°C in the year {year_pass_2C_linear:.1f}"
    )
    # frame5.154  green linear_formula box2 plot
    if frame5_modus < 2018:
       ax.text(
        0.12, # x   0....1 right  
        0.1 , # y   0....1 top 
        linear_formula,
        transform=ax.transAxes,
        fontsize=12,
        va="top",
        color="green",
        bbox={
            "facecolor": "white",
            "alpha": 0.9,
            "edgecolor": "green",
            "boxstyle": "round,pad=0.4",
            "linestyle": "--",      # <-- dashed border
            "linewidth": 2,        # optional: thicker border
        },
    )
    ########################################
    # frame5.161  orange linear2_formula box3 text
    linear_fit2_formula = (
        #f"T = {linear_fit2_year_coefficients[0]:.5f} * year "
        #f"{linear_fit2_year_coefficients[1]:+.1f} °C   R² = {linear_fit2_r_squared:.4f}"
        #f"\n"
        f"Linear fit2 uses last {len(linear_fit2_data)} days => {temp_linear2_decade:.2f}°C /decade"
        f"\n"
        f"Linear fit2 enters Hothouse 2°C in the year {year_pass_2C_linear2:.1f}"
    )
    # frame5.164  orange linear2_formula box3 plot
    if frame5_modus > 2016:
       ax.text(
        0.55,  # x   0....1 right  0.02
        0.22, # y   0....1 top    0.55
        linear_fit2_formula,
        transform=ax.transAxes,
        fontsize=12,
        va="top",
        color="darkorange",
        bbox={
            "facecolor": "white",
            "alpha": 0.9,
            "edgecolor": "orange",
            "boxstyle": "round,pad=0.4",
            "linestyle": ":",      # <-- dashed border
            "linewidth": 2.7,        # optional: thicker border
        },
    )
    ########################################
    # frame5.171  red box4 text ERA5 Temperature moving average
    red_box = (
        # f"ERA5 Temperature moving average over {frame5} days.\n"
        f"{latest_era5_temp:.3f} °C     on    {latest_era5_date:%Y-%m-%d}        ERA5 data"
        f"\n"
        f"{temp_last_365_days:.3f} °C is the average temperature the last 365 days."
        f"\n"
        f"The red curve below is the {rolling_rows} day moving average."
    )
    # frame5.172  red box4 plot
    if frame5_modus < 2024:
      ax.text(
        0.02,  # x   0....1 right
        0.65,  # y   0....1 top
        red_box,
        transform=ax.transAxes,
        fontsize=12,
        va="top",
        color=c501,
        bbox={
            "facecolor": "white",
            "alpha": 0.9,
            "edgecolor": c501,
            "boxstyle": "round,pad=0.4",
            "linewidth": 2.3,        # optional: thicker border
        },
    )

    ##########################################
    # frame5.180 texbox pointing to 2.3°C record 2026-11-28\nHighest Temperature Anomaly
    if frame5_modus < 2020:
       ax.annotate(
        "2.30°C is the new daily record 2026-11-28\nHighest Temperature Anomaly since 100 000 years",
        xy=(
            pd.Timestamp("2026-11-28"),   # x   0....1 right
            2.295,  # (y_601min + y_601max)
        ),
        xycoords="data",
        xytext=(
            0.34,  # x   0....1 right
            0.92), # y   0....1 top
        textcoords="axes fraction",
        ha="left", #  ha="center"
        va="center", # va="center"
        fontsize=12,
        color=c502, # color="pink"
        bbox={
            "boxstyle": "round,pad=0.4",
            "facecolor": "white",
            "edgecolor": c502,
            "alpha": 0.95,
        },
        arrowprops={"arrowstyle": "->", "color": "black", "lw": 1.5},
        zorder=15,
    )

   

    ##########################################
    # frame5.182 texbox pointing to 2026-11-25: 2.173 °C
    if print_debug > 31: 
       ax.annotate(
        "2.173°C     2026-11-25",
        xy=(
            pd.Timestamp("2026-11-25"),   # x   0....1 right
            2.173,  # (y_601min + y_601max)
        ),
        xycoords="data",
        xytext=(
            0.34,  # x   0....1 right
            0.74), # y   0....1 top
        textcoords="axes fraction",
        ha="left", #  ha="center"
        va="center", # va="center"
        fontsize=12,
        color=c502, # color="pink"
        bbox={
            "boxstyle": "round,pad=0.4",
            "facecolor": "white",
            "edgecolor": c502,
            "alpha": 0.95,
        },
        arrowprops={"arrowstyle": "->", "color": "black", "lw": 1.5},
        zorder=15,
    )



    ##########################################
    # frame5.184 texbox pointing to 2026-12-01: 2.143 °C
    if print_debug > 31:
       ax.annotate(
        "2026-12-01: 2.143 °C",
        xy=(
            pd.Timestamp("2026-12-01"),   # x   0....1 right
            2.143,  # (y_601min + y_601max)
        ),
        xycoords="data",
        xytext=(
            0.34,  # x   0....1 right
            0.82), # y   0....1 top 82
        textcoords="axes fraction",
        ha="left", #  ha="center"
        va="center", # va="center"
        fontsize=12,
        color=c502, # color="pink"
        bbox={
            "boxstyle": "round,pad=0.4",
            "facecolor": "white",
            "edgecolor": c502,
            "alpha": 0.95,
        },
        arrowprops={"arrowstyle": "->", "color": "black", "lw": 1.5},
        zorder=15,
    )


    ##########################################
    # frame5.186 texbox pointing to 2026-11-27: 2.0 °C
    if frame5_modus < 2022:
       ax.annotate(
        "November 2026 is first month above 2.05°C",
        xy=(
            pd.Timestamp("2026-11-27"),   # x   0....1 right
            2.05,  # (y_601min + y_601max)
        ),
        xycoords="data",
        xytext=(
            0.1,  # x   0....1 right 34
            0.72), # y   0....1 top 66
        textcoords="axes fraction",
        ha="left", #  ha="center"
        va="center", # va="center"
        fontsize=12,
        color=c502, # color="pink"
        bbox={
            "boxstyle": "round,pad=0.4",
            "facecolor": "white",
            "edgecolor": c502,
            "alpha": 0.95,
        },
        arrowprops={"arrowstyle": "->", "color": "black", "lw": 1.5},
        zorder=15,
    )

    ###############################################################
    # frame5.190 print the headline 
    #    temp_era5_frame5
    #   frame_headline = "Figure 27-11 a plot with ERA5 Temperature and some fits"
    if figure_number > 0:
          ax.set_title(
           f"Figure {figure_number}: ERA5 Temperature with quadratic and linear fits",
           loc="left",
           x=-0.05,
           fontsize=18,
           pad=20,   # gap between title baseline and top of axes (points)
          )
    elif frame_headline != "0":
          ax.set_title(
               frame_headline,
               loc="left",
               x=-0.05,
               fontsize=18,
               pad=20,   # gap between title baseline and top of axes (points)
              )
    elif frame_id_all > 4:   # frame_id_all = 12 # write frame number on left upper corner
         ax.set_title(
           f"Frame5 - Above 2°C the Earth-System is unstable and changes to Hothouse Earth",
           loc="left",
           x=-0.05,
           fontsize=18,
           pad=20,   # gap between title baseline and top of axes (points)
          )
    else:   # frame_id_all = 12 # write frame number on left upper corner
         ax.set_title(
           f"Above 2°C the Earth-System is unstable and changes to Hothouse Earth",
           loc="left",
           x=-0.05,
           fontsize=18,
           pad=20,   # gap between title baseline and top of axes (points)
          )

    # frame5.200 x axis
    ax.set_xlabel("Year")
    # frame5.160 y axis, fontsize=20
    ax.set_ylabel("ERA5 Temperature Anomaly (°C)", fontsize=16)
    # frame5.174 scale the y axis, as declared in config.py
    ax.set_ylim(y_505min, y_505max)

    marker_year = 2026
    marker_date = pd.Timestamp(year=marker_year, month=1, day=1) + pd.to_timedelta(
        (2026.95 - marker_year) * 365 - 1,
        unit="D",
    )
    ax.plot(
        marker_date,
        1.6,
        marker="o",
        markersize=10,
        markerfacecolor="white",
        markeredgecolor="black",
        markeredgewidth=2,
        linestyle="none",
        zorder=10,
    )
    
    # frame5.180 print legend inside the plot
    ax.yaxis.set_major_locator(MultipleLocator(0.5))
    ax.yaxis.set_minor_locator(MultipleLocator(0.1))
     # frame5.180 print X axis numbers
    if frame5_modus > 2025:
        ax.set_xticks(
            [
                pd.Timestamp(year=year, month=1, day=1)
                for year in (1980, 2000, 2020, 2027, 2050)
            ]
        )
    else:
        ax.xaxis.set_major_locator(mdates.YearLocator(5))

    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    # Keep ticks inside the configured frame5 date range.
    ax.set_xlim(
        pd.Timestamp(year=x_frame5_min, month=1, day=1),
        pd.Timestamp(year=x_frame5_max, month=12, day=31),
    )
    # frame5.200
    year_gridlines = pd.date_range(
        start=f"{x_frame5_min}-01-01",
        end=f"{x_frame5_max}-01-01",
        freq="5YS",
    )
    # frame5.210
    ax.vlines(
        year_gridlines,
        0,
        1,
        transform=ax.get_xaxis_transform(),
        color="0.85",
        linewidth=0.5,
        zorder=0,
    )
    if frame5_modus > 2025:
        ax.axvline(
            pd.Timestamp(year=2027, month=1, day=1),
            color="black",
            linestyle="--",
            linewidth=1.5,
            zorder=2,
        )
    # frame5.220
    ax.grid(True, which="major", axis="y", alpha=0.3)
    ax.grid(True, which="minor", axis="y", alpha=0.15)

    #####################################################################
    # frame5.230
    if frame5_modus > 2025:
        warming_bands = (
            (y_505min, 1.0, "#72B7A1", 0.13),
            (1.0, 1.5, "#F5D45C", 0.25),
            (1.5, 2.0, "#EF9A42", 0.25),
            (2.0, y_505max, "#D98282", 0.20),
        )
        for band_min, band_max, band_color, band_alpha in warming_bands:
            band_min = max(band_min, y_505min)
            band_max = min(band_max, y_505max)
            if band_min < band_max:
                ax.axhspan(
                    band_min,
                    band_max,
                    color=band_color,
                    alpha=band_alpha,
                    zorder=0,
                )

        left_band_labels = (
            (0.8, "Corridor of Life", "#36D322", "bold"),
            (1.3, "Danger Zone", "#151103", "normal"),
            (1.8, "Overshoot Window", "#130101", "normal"),
            (2.2, "Hothouse Earth", "#E82727", "bold"),
        )
        right_band_labels = (
            (2.8, "Hothouse", "red", "bold", 18, x_frame5_max),
            (2.6, "3°C in 2100", "black", "normal", 12, x_frame5_max),
            (1.9, "Overshoot", "green", "bold", 18, x_frame5_max),
            (1.9, "Today", "black", "bold", 18, 2025),
            (1.7, "Observed 2026 ERA5 1.6°C", "black", "normal", 12, 2025),
            (1.75, "best case peak 1.8°C", "green", "normal", 12, x_frame5_max),
            (1.6, "1.6°C in 2100", "green", "normal", 12, x_frame5_max),
        )
        for y_value, label, text_color, weight in left_band_labels:
            if y_505min <= y_value <= y_505max:
                ax.text(
                    0.01,
                    y_value,
                    label,
                    transform=ax.get_yaxis_transform(),
                    ha="left",
                    va="center",
                    color=text_color,
                    fontweight=weight,
                    fontsize=16,
                    zorder=5,
                    bbox={"facecolor": "white", "alpha": 0.65, "edgecolor": "none", "pad": 1.5},
                )
        for y_value, label, text_color, weight, fontsize, x_year in right_band_labels:
            if y_505min <= y_value <= y_505max:
                ax.text(
                    pd.Timestamp(year=x_year, month=1, day=1),
                    y_value,
                    label,
                    ha="right",
                    va="center",
                    color=text_color,
                    fontweight=weight,
                    fontsize=fontsize,
                    zorder=5,
                    bbox={"facecolor": "white", "alpha": 0.65, "edgecolor": "none", "pad": 1.5},
                )
        for threshold in (1.0, 1.5, 2.0):
            if y_505min < threshold < y_505max:
                ax.axhline(
                    threshold,
                    color="0.35",
                    linewidth=0.8,
                    linestyle="--",
                    zorder=1,
                )
    else:
        ax.axhspan(1.5, 2.0, color="#2196D19A", alpha=0.06, zorder=0)

    # frame5.230 print the legend (line 1 line 2 line 3)
    ax.legend(loc="upper left")

    if frame5_modus <= 2025:
        ax.axhspan(1.5, 2.0, color="#2196D19A", alpha=0.06, zorder=0)


    ##################################
    # frame5.240  text_plot_line1
    lrx = -0.06
    text1 = (  f"    Linear    fit1 : "
                    f"T = {linear_year_coefficients[0]:.4f} * year "
                    f"{linear_year_coefficients[1]:+.1f}        R² = {linear_r_squared:.4f}"
                    f"     The linear fit1_1980-2026_  enters the Hothouse Earth 2°C in the year {year_pass_2C_linear:.1f}"
                    f" " )
    lry = -0.13
    ax.text(-0.08, lry , text1, color="green", fontname="Arial", fontsize=12,  transform=ax.transAxes)


    ##################################
    # frame5.250 text_plot_line2
    text_line2 = (  f"    Quadratic fit: "
                    f"T = {quadratic_year_coefficients[0]:.5f} year^2 "
                    f"{quadratic_year_coefficients[1]:+.1f} year "
                    f"{quadratic_year_coefficients[2]:+.1f}; R² = {quadratic_r_squared:.3f}"  
                    f"    The quadratic fit3_1980-2026_ enters the Hothouse 2°C  in the year {year_pass_2C_quadratic:.1f}"
                    f" " )
    lry = -0.19
    ax.text(-0.08, lry , text_line2, color="purple", fontname="Arial", fontsize=12,  transform=ax.transAxes)

    
    ##################################
    # frame5.260  text_plot_line3
    text3 = ( f"    {latest_era5_date:%Y-%m-%d} "
               f"  Temperature={latest_era5_temp:.3f}°C  Last 10days={temp_last_10_days:.3f}°C"
               f"  30d={temp_last_30_days:.3f}°C"
               f"  90d={temp_last_90_days:.3f}°C"
               f"  180d={temp_last_180_days:.3f}°C"
               f"  last year={temp_last_365_days:.3f}°C "
                    f" " )
    lry = -0.26
    ax.text(-0.08, lry , text3, color="black", fontname="Arial", fontsize=12,  transform=ax.transAxes)

    ##################################
    # frame5.270 print_line4
    text_below4 = (f"Source"
                  f" https://sites.ecmwf.int/data/climatepulse/data/series/"
                  f" era5_daily_series_2t_global.csv"
                  f"           last ERA5 entry: {latest_era5_date:%Y-%m-%d}"
                )
    lry = -0.32
    ax.text(lrx, lry , text_below4, color="black", fontname="Arial", fontsize=12, transform=ax.transAxes)


    #############################
    # frame5.280  print_line5
    text_below5 = (f"    https://thomas1960.substack.com/ "
                  f"   "
                  f"     https://github.com/Boettcher1960/5_CO2_EEI_T"
                  f"        frame5    version ={v}"
                  f"  ")
    lry = -0.39
    ax.text(-0.08, lry , text_below5, color="black", fontname="Arial", fontsize=12,transform=ax.transAxes)



    if print_debug > 10:
       print(f"Last ERA5 source date: {latest_era5_date:%Y-%m-%d}")
       print(f"Average temperature of the last   1 day : {latest_era5_temp:.3f} °C")
    if print_debug > 11:
       print(f"Average temperature of the last  10 days: {temp_last_10_days:.3f} °C")
       print(f"Average temperature of the last  30 days: {temp_last_30_days:.3f} °C")
       print(f"Average temperature of the last  90 days: {temp_last_90_days:.3f} °C")
       print(f"Average temperature of the last 180 days: {temp_last_180_days:.3f} °C")
       print(f"Average temperature of the last 365 days: {temp_last_365_days:.3f} °C")
       print("Temperatures for the last 14 days:")
    if print_debug > 12:
       for row in last_14_days.itertuples(index=False):
           print(f"{row.date:%Y-%m-%d}: {row.temperature:.3f} °C")
    if print_debug > 9:
       print()
       print(
           "Frame5 quadratic fit: "
           f"T = {quadratic_year_coefficients[0]:.9f} year^2 "
           f"{quadratic_year_coefficients[1]:+.9f} year "
           f"{quadratic_year_coefficients[2]:+.9f}; R² = {quadratic_r_squared:.6f}"
            )
    if print_debug > 10:
       print()
       print(f"Frame5 quadratic formula: {quadratic_formula.replace(chr(10), '; ')}")
       print(f"year_pass_1C7_quadratic: {year_pass_1C7_quadratic:.3f}")
       print(f"year_pass_2C_quadratic: {year_pass_2C_quadratic:.3f}")
       print(f"year_pass_2C5_quadratic: {year_pass_2C5_quadratic:.3f}")
       print()           
    if print_debug > 9:
       print(f"Frame5 linear formula: {linear_formula.replace(chr(10), '; ')}")
       print(
          "Frame5 linear fit: "
           f"T = {linear_year_coefficients[0]:.9f} year "
           f"{linear_year_coefficients[1]:+.9f}; R² = {linear_r_squared:.6f}"
           )
       print(f"year_pass_2C_linear: {year_pass_2C_linear:.3f}")
    if print_debug > 9:
       print(
           f"Frame5 linear fit2 ({len(linear_fit2_data)} rows): "
           f"T = {linear_fit2_year_coefficients[0]:.9f} year "
           f"{linear_fit2_year_coefficients[1]:+.9f}; "
           f"R² = {linear_fit2_r_squared:.6f}"
           )
        # calculate the decadial temperature change
       print(f"temp_linear2_decade: {temp_linear2_decade:.3f} °C per decade")
       print(f"year_pass_2C_linear2: {year_pass_2C_linear2:.3f}")
    

    if frame_save > 2:
       dir1 = f"temp/" # dir1 = save_dir # = f"temp/"  
       filename = "frame5_era5_temperature.png"
       main_save_file( fig, dir1 , filename )

    if frame_save > 4:
       dir1 = f"temp/" # dir1 = save_dir # = f"temp/"  
       filename = "ERA5.csv"
       main_save_csv( output_data , dir1 , filename )


    plt.show()
    save_png5(fig) # save the figure on desktop

    if print_debug > 5:
           print(f"temp_1239: end of frame5_era5_temperature.png ")

    plt.close(fig)
    # end frame 5





###########################################################################
#   frame6 line 1137
###########################################################################
# frame6 = 4 # 1=create ERA5 trailing 365-day temperature figure
# frame6_days_linear_fit = 50 # use 30 days for quadratic fit
#     frame6_days_linear_fit = 30
# figure_number = 5 # write figure 9 and use the 48 month averaging
###########################################################################
def temp_500_days_frame6():
    """Plot the daily trailing 365-day ERA5 temperature average."""
    source_url = (
        "https://sites.ecmwf.int/data/climatepulse/data/series/"
        "era5_daily_series_2t_global.csv"
    )
    output_plot = "temp/frame6_era5_temp_last_365_days.png"
    tls_context = ssl.create_default_context(cafile=certifi.where())
    # frame6.10 read ERA5 raw data since 1940 one row per day
    with urlopen(source_url, context=tls_context, timeout=30) as response:
        data = pd.read_csv(response, comment="#")
    # frame6.11 read ERA5 raw data
    required_columns = {"date", "ano_91-20"}
    # print("temp__80: ", required_columns)
    # frame6.13 Error_510 
    missing_columns = required_columns.difference(data.columns)
    if missing_columns:
        raise ValueError(
            "Error_601  ERA5 source is missing required columns: "
            f"{', '.join(sorted(missing_columns))}"
        )
    plot_box= 10
    # frame6.15 copy into data field
    data = data.loc[:, ["date", "ano_91-20"]].copy()
    # frame6.16
    data["date"] = pd.to_datetime(data["date"], errors="raise")
    # frame6.1
    data["ano_91-20"] = pd.to_numeric(data["ano_91-20"], errors="raise")
    # frame6.18
    data = (
        data.dropna(subset=["date", "ano_91-20"])
        .sort_values("date")
        .drop_duplicates(subset="date", keep="last")
        .reset_index(drop=True)
    )
    # frame6.19 Error_511
    if len(data) < 365:
        raise ValueError(
            "Error_602 ERA5 source must contain at least 365 valid daily records to "
            f"calculate the trailing average; got {len(data)}"
        )
    # frame6.20 get the number of the day 1 to 365
    day_numbers = data["date"].dt.dayofyear.to_numpy(dtype=float)
    # frame6.21 
    leap_years = data["date"].dt.is_leap_year.to_numpy()
    # frame6.22
    after_leap_day = leap_years & (data["date"].dt.month.to_numpy() > 2)
    # frame6.23 
    leap_days = (
        leap_years
        & (data["date"].dt.month.to_numpy() == 2)
        & (data["date"].dt.day.to_numpy() == 29)
    )
    # frame6.26
    day_numbers[after_leap_day] -= 1
    # frame6.27
    day_numbers[leap_days] -= 0.5

    # frame6.30 no 0.88°C offset use 0.8...0.96
    # 0,80 °C im Juli/August bis 0,96 °C im Januar/Februar)
    data["daily_offset"] = daily_temperature_offset(day_numbers)
    # frame6.32 
    data["temperature"] = data["ano_91-20"] + data["daily_offset"]
    
    ######################################
    # frame6.34 calculate rolling 365 average line 1190
    data["temperature_average_365_days"] = (
        data["temperature"].rolling(window=365, min_periods=365).mean()
    )

    ######################################
    # frame6.36 copy last 1200 days to compare 2026 with 2024
    #              last_30_days = data.tail(30).copy()
    #              last_400_days = data.tail(400).copy()
    last_400_days = data.tail(1200).copy()


    # frame6.38 last date
    latest_era5_date = data["date"].max()
    # frame6.39
    date_365_days_ago = latest_era5_date - pd.Timedelta(days=365)
    # frame6.40 
    temperature_365_days_ago = last_400_days.loc[
        last_400_days["date"] == date_365_days_ago
    ]
    # frame6.41 latest day
    temp_last_1_day = data["temperature"].tail(1).mean()
    # frame6.42 last 10 days average temperature
    temp_last_10_days = data["temperature"].tail(10).mean()
    # frame6.43 last 30 days average temperature
    temp_last_30_days = data["temperature"].tail(30).mean()
    # frame6.44 last 90 days average temperature
    temp_last_90_days = data["temperature"].tail(90).mean()
    # frame6.45 last 180 days average temperature
    temp_last_180_days = data["temperature"].tail(180).mean()
    # frame6.46 last 365 days average temperature
    temp_last_365_days = data["temperature"].tail(365).mean()


    # frame6.47 plot_start_date
    # plot_start_date = latest_era5_date - pd.DateOffset(years=1) 
    if x_frame6_min < 2024:
        # rame6.48 plot_start_date = pd.Timestamp(year=x_frame6_min, month=1, day=1)
        plot_start_date = latest_era5_date - pd.DateOffset(years=3) 
    elif x_frame6_min < 2025:
        plot_start_date = latest_era5_date - pd.DateOffset(years=2) 
    else:
        plot_start_date = latest_era5_date - pd.DateOffset(years=1)
    if print_debug > 28:     
       print(f"temp_era5_frame6: plot_start_date = {plot_start_date:%Y-%m-%d}")
    # frame6.52 plot_start_date
    plot_start_date =plot_start_date - pd.Timedelta(days=60)  # subtract one day to include the last year
    if print_debug > 28:
       print(f"temp_era5_frame6: plot_start_date = {plot_start_date:%Y-%m-%d}")

    # frame6.54 plot_end_date
    plot_end_date = latest_era5_date + pd.Timedelta(days=60)  # add 90 days to include the last year
    if print_debug > 28:
       print(f"temp_era5_frame6: plot_end_date = {plot_end_date:%Y-%m-%d}")
    # frame6.56
    plot_data = data.loc[
        data["date"].between(plot_start_date, latest_era5_date)
        & data["temperature_average_365_days"].notna()
    ]
    # frame6.58 Error_
    if plot_data.empty:
        raise ValueError(
            "Error_605 ERA5 source has no valid 365-day averages in the requested "
            f"plot interval starting {plot_start_date:%Y-%m-%d}"
        )
    if (
        not isinstance(frame6_days_linear_fit, int)
        or frame6_days_linear_fit < 3
    ):
        raise ValueError(
            "Error_606 frame6_days_linear_fit must be an integer of at least 3; "
            f"got {frame6_days_linear_fit!r}"
        )
    
    # frame6.61 
    fit_start_date = latest_era5_date - pd.Timedelta(
        days=frame6_days_linear_fit - 1
    )
    # frame6.63 fit_data
    fit_data = plot_data.loc[plot_data["date"] >= fit_start_date].copy()
    # frame6.64 Error_607
    if len(fit_data) < 3:
        raise ValueError(
            f"Error_607 At least three valid daily averages are required for the "
            f"{frame6_days_linear_fit}-day fits; got {len(fit_data)}"
        )
    # frame6.66 fit_data 
    fit_x = (fit_data["date"] - latest_era5_date).dt.days.to_numpy()
    fit_y = fit_data["temperature_average_365_days"].to_numpy()
    # frame6.69 fit_data linear
    linear_coefficients = np.polyfit(fit_x, fit_y, 1)

    # frame6.70 fit_data quadratic
    quadratic_coefficients = np.polyfit(fit_x, fit_y, 2)
    # frame6.71 fit_data
    target_date = pd.Timestamp("2026-12-31")
    target_days = (target_date - latest_era5_date).days
    # frame6.73 fit_data temperature 2027 with linear fit
    temp504_2027_linear = float(
        np.polyval(linear_coefficients, target_days)
    )
    # frame6.74 fit_data temperature 2027 with quadratic fit
    temp504_2027_quadratic = float(
        np.polyval(quadratic_coefficients, target_days)
    )
    # frame6.76
    linear_fit_values = np.polyval(linear_coefficients, fit_x)
    # frame6.77 
    quadratic_fit_values = np.polyval(quadratic_coefficients, fit_x)

    fit_curve_dates = pd.date_range(fit_start_date, plot_end_date, freq="D")
    fit_curve_x = (fit_curve_dates - latest_era5_date).days.to_numpy()
    linear_fit_curve = np.polyval(linear_coefficients, fit_curve_x)
    # frame6.81
    quadratic_fit_curve = np.polyval(quadratic_coefficients, fit_curve_x)
    # frame6.82
    total_sum_squares = np.sum((fit_y - fit_y.mean()) ** 2)
    # frame6.83
    linear_r_squared = (
        1 - np.sum((fit_y - linear_fit_values) ** 2) / total_sum_squares
        if total_sum_squares > 0
        else float("nan")
    )
     # frame6.85
    quadratic_r_squared = (
        1 - np.sum((fit_y - quadratic_fit_values) ** 2) / total_sum_squares
        if total_sum_squares > 0
        else float("nan")
    )
    # frame6.88
    # os.makedirs(os.path.dirname(output_plot), exist_ok=True)

    ########################################
    # frame6.89 size 13 inch wide 7 inch high
    fig, ax = plt.subplots(figsize=(13, 8))

    ########
    # frame6.90 a pink band for first days in 2027
    ax.axvspan(
        pd.Timestamp("2026-12-15"),
        pd.Timestamp("2027-01-01"),
        color="pink",
        alpha=0.25,
        zorder=0,
    )

    # frame6.92
    #c601="#b22222" # color in frmame 6 for temperature_average_365_days
    ax.plot(
        plot_data["date"],
        plot_data["temperature_average_365_days"],
        color=c601,
        linewidth=3,
        label="ERA5 trailing 365-day average",
    )

    ########
    # frame6.94 green for linear_formula
    ax.plot(
        fit_curve_dates,
        linear_fit_curve,
        color="green",
        linestyle=":",
        linewidth=2,
        label=f"Linear fit (last {frame6_days_linear_fit} days)",
    )

    ########
    # frame6.96 purple for quadratic_fit_curve
    if plot_box<13:
       ax.plot(
        fit_curve_dates,
        quadratic_fit_curve,
        color="purple",
        linestyle="--",
        linewidth=2,
        label=f"Quadratic fit (last {frame6_days_linear_fit} days)",     )

    ####################################################
    # frame6.100 headline   header = f"Figure {figure_number}: Global Surface Temperature, calculated as 365-day running average   {latest_era5_date:%Y-%m-%d}"
    if figure_number > 0:
        header = f"Figure {figure_number}: Global Surface Temperature, calculated as 365-day running average   {latest_era5_date:%Y-%m-%d}"
        # frame6.82 print the headline
        ax.text(-0.05, 1.05, header, color="black", fontname="Arial", fontsize=trs,
                            transform=ax.transAxes)
    # frame6.101 print the headline frame_headline = "Figure 27-11 a plot with ERA5 Temperature and some fits"
    elif frame_headline != "0":
          ax.set_title(
               frame_headline,
               loc="left",
               x=-0.05,
               fontsize=18,
               pad=20,   # gap between title baseline and top of axes (points)
              )
    # frame6.102 print the default headline
    else:
         ax.set_title(
           f"frame6_era5_temperature anomaly calculated as 365-day running average",
           loc="left",
           x=-0.05,
           fontsize=18,
           pad=20,   # gap between title baseline and top of axes (points)
          )

    # frame6.103 latest_era5_temp = data["ano_91-20"].iloc[-1] + frame5_offset
    latest_era5_temp = data.loc[
        data["date"].eq(latest_era5_date), "temperature"
    ].iloc[-1]
    # frame6.105  365-day average temperature
    latest_365_day_average = plot_data.loc[
        plot_data["date"].eq(latest_era5_date),
        "temperature_average_365_days",
    ].iloc[-1]

    ##########################################
    # frame6.110  box1 for overview
    c602="black"
    temp_diff = 1.6 - latest_365_day_average
    box1 = (
        f"James Hansen forecast was correct:"
        f"\n"
        f"2026 is GISS and era5 warmest year."
        #f"\n"     
        f"\n"     
        f"EEI and ocean heat are driving the temperature."
        f"\n"
        f"ECS is 4.5°C , the warming for doubling of CO2."
        #f"\n"
    )
    # frame6.112 red box for overview
    ax.text(
        0.18,  # x   0....1 right
        0.55,  # y   0....1 top
        box1,
        transform=ax.transAxes,
        ha="left",
        va="top",
        fontsize=16,
        color=c602,
        bbox={
            "facecolor": "white",
            "alpha": 0.9,
            "edgecolor": c602,
            "boxstyle": "round,pad=0.4",
        },
    )



    ##########################################
    # frame6.114 red box for overview
    # temp_diff = 1.6 - latest_365_day_average
    red_box = (
        #f"{latest_era5_temp:.3f} °C     with    "
        #f"{latest_era5_date:%Y-%m-%d}        ERA5 data"
        #f"\n"
        f"{latest_365_day_average:.3f} °C is the average temperature "
        f"over the last 365 days."
        f"\n"
        f"1.600°C was the globaly hottest year 2024. "
        f"\n"
        f"{temp_diff:.3f} °C are needed to make 2026 warmer than 2024."
        f"\n"
        f"The red curve below is the 365-day moving average."
    )
    # frame6.116 red box for overview
    if plot_box < 16:
       ax.text(
        0.18,  # x   0....1 right
        0.8,  # y   0....1 top
        red_box,
        transform=ax.transAxes,
        ha="left",
        va="top",
        fontsize=16,
        color=c601,
        bbox={
            "facecolor": "white",
            "alpha": 0.9,
            "edgecolor": c601,
            "boxstyle": "round,pad=0.4",
        },
    )
    plot_box= 10
    ##########################################
    # frame6.120 green box for linear_formula
    linear_formula = (
        #f"Linear fit R² = {linear_r_squared:.4f} see green dotted curve"
        #f"\n"
        #f"T = {linear_coefficients[0]:+.6f} × d "
        #f"{linear_coefficients[1]:+.6f} °C"
        #f"\n"
        #f"d = days since {latest_era5_date:%Y-%m-%d}"
        #f"\n"
        f"{temp504_2027_linear:.3f} °C"
        f" is the linear forecast {target_date:%Y-%m-%d} "
    )
    # frame6.124 green box for linear_formula
    if plot_box < 5:
       ax.text(
        0.59,   # x   0....1 right
        0.90,   # y
        linear_formula,
        transform=ax.transAxes,
        va="top",
        color="green",
        bbox={
            "facecolor": "white",
            "alpha": 0.9,
            "edgecolor": "green",
            "boxstyle": "round,pad=0.4",
        },
    )
    ##########################################
    # frame6.126 green box for linear_formula
    ax.annotate(
            linear_formula,
            xy=(
                pd.Timestamp("2027-01-01"),
                temp504_2027_linear ,  # y
            ),
            xycoords="data",
            xytext=(0.5, 0.87),
            textcoords="axes fraction",
            ha="left", #  ha="center"
            va="center",
            fontsize=12,
            color="green",
            bbox={
                "boxstyle": "round,pad=0.4",
                "facecolor": "white",
                "edgecolor": "green",
                "alpha": 0.95,
                "linestyle": ":", 
            },
            arrowprops={"arrowstyle": "->", 
                 "color": "green", 
                 "lw": 1.5,
                 "linestyle": ":",
                  },
            zorder=15,
        )


    ##########################################
    # frame6.130 purple box for quadratic_formula frame6_days_linear_fit = 30
    quadratic_formula = (
        #f"{temp504_2027_quadratic:.3f} °C temperature with last {frame6_days_linear_fit} days analyzed."
        #f"\n"
        # f"d = days since {latest_era5_date:%Y-%m-%d}\n"
        #f"T = {quadratic_coefficients[0]:+.8f} × d² "
        #f"{quadratic_coefficients[1]:+.6f} × d "
        #f"{quadratic_coefficients[2]:+.6f} °C"
        #f"\n"
        #f"Quadratic fit R² = {quadratic_r_squared:.4f} see purple curve"
        #f"\n"
        f"{temp504_2027_quadratic:.3f} °C"
        f" is the quadratic forecast {target_date:%Y-%m-%d} "
    )
    # frame6.134 purple box for quadratic_formula
    if plot_box < 4:
       ax.text(
        0.59, # x
        0.97,
        quadratic_formula,
        transform=ax.transAxes,
        va="top",
        color="purple",
        bbox={
            "facecolor": "white",
            "alpha": 0.9,
            "edgecolor": "purple",
            "boxstyle": "round,pad=0.4",
        },
        )

    ##########################################
    # frame6.136 purple box for quadratic_formula
    ax.annotate(
            quadratic_formula,
            xy=(
                pd.Timestamp("2027-01-01"),
                1.608 ,  # y
            ),
            xycoords="data",
            xytext=(0.5, 0.95),
            textcoords="axes fraction",
            ha="left", #  ha="center"
            va="center",
            fontsize=11,
            color="purple",
            bbox={
                "boxstyle": "round,pad=0.4",
                "facecolor": "white",
                "edgecolor": "purple",
                "alpha": 0.95,
                "linestyle": "--", 
            },
            arrowprops={"arrowstyle": "->", 
                        "color": "purple", 
                        "lw": 1.5 ,
                        "linestyle": "--",
                        },
            zorder=15,
        )


   
    ##########################################
    # frame6.144 textbox pointing to 2027
    ax.annotate(
        "will 1.6°C\nbe reached\nend of 2026\n         ?",
        xy=(
            pd.Timestamp("2027-01-01"),
            temp504_2027_quadratic ,  # (y_601min + y_601max) / 2,
        ),
        xycoords="data",
        xytext=(0.88, 0.60),
        textcoords="axes fraction",
        ha="left", #  ha="center"
        va="center",
        bbox={
            "boxstyle": "round,pad=0.4",
            "facecolor": "white",
            "edgecolor": "black",
            "alpha": 0.95,
        },
        arrowprops={"arrowstyle": "->", "color": "black", "lw": 1.5},
        zorder=15,
    )


    ##########################################
    # frame6.146 texbox pointing to now 2026-12-13
    date146 = f"{latest_era5_date:%Y-%m-%d}"
    text147 = f"latest date\n{latest_era5_date:%Y-%m-%d}\n{latest_era5_temp:.3f} °C"
    ax.annotate(
          text147,   # "latest date\n2026-11-28",
          xy=(
              pd.Timestamp(date146),  # pd.Timestamp("2026-11-28"),
              y_601min ,  # (y_601min + y_601max) / 2,
          ),
          xycoords="data",
          xytext=(0.76, 0.20),
          textcoords="axes fraction",
          ha="left", #  ha="center"
          va="center",
          bbox={
              "boxstyle": "round,pad=0.4",
              "facecolor": "white",
              "edgecolor": "black",
              "alpha": 0.95,
          },
          arrowprops={"arrowstyle": "->", "color": "black", "lw": 1.5},
          zorder=15,
      )


    ##########################################
    # frame6.148 texbox pointing to last year 2025-12-07
    row = last_400_days.iloc[834]
    date148 = f"{row['date']:%Y-%m-%d}"
    text149 = f"last year\n{row['date']:%Y-%m-%d}:\n{row['temperature']:.3f}°C"
    ax.annotate(
          text149,   # "latest date\n2026-11-28",
          xy=(
              pd.Timestamp(date148),  # pd.Timestamp("2026-11-28"),
              y_601min ,  # (y_601min + y_601max) / 2,
          ),
          xycoords="data",
          xytext=(0.04, 0.20),
          textcoords="axes fraction",
          ha="left", #  ha="center"
          va="center",
          bbox={
              "boxstyle": "round,pad=0.4",
              "facecolor": "white",
              "edgecolor": "black",
              "alpha": 0.95,
          },
          arrowprops={"arrowstyle": "->", "color": "black", "lw": 1.5},
          zorder=15,
      )


    ##########################################
    # frame6.150 text line 1 below the plot
    text_below1 = (f"{latest_era5_date:%Y-%m-%d} "
        f"  Temperature={latest_era5_temp:.3f}°C  Last 10days={temp_last_10_days:.3f}°C"
        f"  30d={temp_last_30_days:.3f}°C"
        f"  90d={temp_last_90_days:.3f}°C"
        f"  180d={temp_last_180_days:.3f}°C"
        f"  last year={temp_last_365_days:.3f}°C "
        )
    # frame6.154 line 1 below the plot   lry = -0.4     tr2y = -.26  tr4y = -.40
    lry = -0.21
    lrx = -0.06
    ax.text(lrx, lry , text_below1, color="black", fontname="Arial", fontsize=12,
            transform=ax.transAxes)

    ##########################################
    # frame6.160 text line 2 below the plot
    text_below2 = (f"Source"
                  f" https://sites.ecmwf.int/data/climatepulse/data/series/"
                  f" era5_daily_series_2t_global.csv"
                  f"           last ERA5 entry: {latest_era5_date:%Y-%m-%d}"
                )
    # frame6.164 line 2 below the plot
    lrx = -0.06
    lry = -0.26
    ax.text(lrx, lry , text_below2, color="black", fontname="Arial", fontsize=12,
            transform=ax.transAxes)

    ##########################################
    # frame6.170 text line 3 below the plot
    text_below3 = (f"     https://thomas1960.substack.com/ "
                  f"   "
                  f"     https://github.com/Boettcher1960/5_CO2_EEI_T"
                  f"                  version ={v}"
                  f"  ")
    # frame6.174 text line 3
    lry = -0.32
    ax.text(-0.08, lry , text_below3, color="black", fontname="Arial", fontsize=12,
            transform=ax.transAxes)

    ##########################################
    # frame6.180
    ax.set_xlabel("Date")
    ax.set_ylabel("Temperature Anomaly (°C)")
     # frame6.188   scale the x axis
    ax.set_xlim(plot_start_date, plot_end_date)
    # frame6.190   scale the y axis
    ax.set_ylim(y_601min, y_601max)

    # frame6.195 temperature band 1.5 to 2.0 °C
    ax.axhspan(1.57, 1.6, color="#2196D19A", alpha=0.06, zorder=0)

    ##########################################
    # frame6.200 grid net
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=1))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m-%d"))
    ax.yaxis.set_major_locator(MultipleLocator(0.05))
    ax.yaxis.set_minor_locator(MultipleLocator(0.01))

    ax.grid(True, which="major", alpha=0.3)
    ax.grid(True, which="minor", axis="y", alpha=0.15)

    ##########################################
    # frame6.220 grey line for the latest era5 date
    ax.axvline(latest_era5_date, color="0.4", linestyle="--", linewidth=1)

    # frame6.222 grey line for the latest era5 date - 365
    ax.axvline(latest_era5_date - pd.Timedelta(days=365), color="0.4", linestyle="--", linewidth=1)

    ##########################################
    # frame6.230 the smal legend inside the plot
    ax.legend(loc="upper left")
    fig.autofmt_xdate()
    fig.tight_layout()

     ##########################################
    # frame6.240 frame_save = 0 # 0=no save 2=save png desktop    9 save all
    # save_root = f"/Users/thomasboettcher/Desktop/save"   # path2 = f"/Users/thomasboettcher/Desktop/{filename}"
    #
    dir1 = "temp/"
    filename = "frame6_era5_temp_last_365_days.png"
    if frame_save > 1:
       main_save_file( fig , dir1 , filename )

       # output_path = save_root + dir1 + filename

    # frame6.250 
    print(
        f"latest ERA5 date: {latest_era5_date:%Y-%m-%d}; "
        f"Average temperature of the last 365 days: "
        f"{latest_365_day_average:.3f} °C  frame6"
    )
    
    # frame6.280 print year 2025 to 2026 difference
    if print_debug > 18:
       for i in range(9, 35):
           row = last_400_days.iloc[i]
           row2 = last_400_days.iloc[i+365]
           diff = row2['temperature'] - row['temperature']
           print( f"{row['date']:%Y-%m-%d}: "    # print( f"{i}: {row['date']:%Y-%m-%d}: "
                  f"{row['temperature']:.3f} °C  "
                  f" {row2['date']:%Y-%m-%d}: "
                  f"{row2['temperature']:.3f} °C"     
                  f"  Difference: {diff:.3f} °C")
    
    if print_debug > 18:
       # frame6.290 print year 2024
       print()
       for i in range(470, 480):      #    row = last_400_days.iloc[i]
           row = last_400_days.iloc[i]
           print(
               f"{row['date']:%Y-%m-%d}: "
               f"{row['temperature']:.1f} °C           {i}:  year 2024"  )


       print(f"31000 temp {data['temperature_average_365_days'].iloc[31000]:.3f}")  # 31754 is 2026-12-09 
       print(f" {data['temperature_average_365_days'].iloc[31000]:.3f}    ")  # 31754 -365 = 31389 is 2025-12-09   
       print(f" {data['temperature_average_365_days'].iloc[31411]:.3f}  2025-12-31  ")  # 31754 is 2026-12-09; 31754 -365 +31 -9    = 31411 is 2025-12-31  
       print(f" {data['temperature_average_365_days'].iloc[31046]:.3f}  2024-12-31  ")  #  = 31411 - 365 = 31046 is 2024-12-31 
       #print(f" {data['temperature_average_365_days'].iloc[30681]:.3f}  2023-12-31  ")  #  = 31411 - 365 = 30681 is 2023-12-31 
    # frame6.300 

    # frame6.310 print the averages
    if print_debug > 8:
           print("                             frame6.310   ")
           print(f"{latest_era5_date:%Y-%m-%d}: {temp_last_1_day:.3f} °C latest era5 daily value.")
           print(f"Average temperature of the last  10 days: {temp_last_10_days:.3f} °C")
           print(f"Average temperature of the last  30 days: {temp_last_30_days:.3f} °C")
           print(f"Average temperature of the last  90 days: {temp_last_90_days:.3f} °C")
           print(f"Average temperature of the last 180 days: {temp_last_180_days:.3f} °C")
           print(f"Average temperature of the last 365 days: {temp_last_365_days:.3f} °C")

    # frame6.320 print 
    if print_debug > 8:
         #last_400_days = data.tail(400).copy()
        sum = 0.0 
        for i in range(440, 470): # range(126, 470)
            row2024 = last_400_days.iloc[i]
            row2026 = last_400_days.iloc[i+730]  # 365*2 = 730

            diff = row2026['temperature'] - row2024['temperature']
            sum = sum + diff
            d365 = (sum*1000)/365
            if i > 462:
              print(
              f"{row2026['date']:%Y-%m-%d}: "
              f"{row2026['temperature']:.2f}°C" 
              # 
              f"    {row2024['date']:%Y-%m-%d} "   
              f"{row2024['temperature']:.1f}°C "
               f" difference {diff:.2f}, "
                      #f"   +{d365:.4f}" 
                      #f" ={row2026['temperature_average_365_days']:.3f}°C ave."
              # f" year 2024 leads {sum:.2f} {d365:.4f} mK" 
              #f" summed={sum:.2f} " 
              #f" {d365:.4f} mK" 
                    ) 
        # sum2= sum/19
        # print(           f"   sum out of 345 days {sum:.4f} every day {sum2:.4f}  "     )
    # frame6.330 print 
    if print_debug > 8:
         #last_400_days = data.tail(400).copy()
        print()
        print("                             frame6.330   ")
        sum = 0.0 
        # 123 on 2026-12-13     122 on 2026-12-14   
        for i in range(123, 470): # range(126, 470) on 2026-12-10  
            row2024 = last_400_days.iloc[i]
            row2026 = last_400_days.iloc[i+730]  # 365*2 = 730

            diff = row2026['temperature'] - row2024['temperature']
            sum = sum + diff
            d365 = (sum*1000)/365
            if i < 128 or i > 462:
              print(
              f"{row2026['date']:%Y-%m-%d}: "
              f"{row2026['temperature']:.2f}°C" 
              # 
              f"    {row2024['date']:%Y-%m-%d} "   
              f"{row2024['temperature']:.1f}°C "
               f" difference {diff:.2f}, "
                      #f"   +{d365:.4f}" 
                      #f" ={row2026['temperature_average_365_days']:.3f}°C ave."
              #f"  2024 {sum:.2f} {d365:.4f} mK" 
              f" sum={sum:.2f} " 
              #f" {d365:.4f} mK" 
                    ) 
        # sum2= sum/19
        # print(           f"   sum out of 345 days {sum:.4f} every day {sum2:.4f}  "     )
    # frame6.340 print 
    if print_debug > 8:
        print(f"                             frame6.340   sum={sum:.2f}  {row2026['date']:%Y-%m-%d}  " )

    plt.show()
    # frame6.323 save on desktop
    save_png5(fig)

    # frame6.327
    plt.close(fig)
    # frame6.333.end of function




###########################################################################
# frame7: compare daily ERA5 temperatures by calendar day
###########################################################################
def temp_era5_frame7():
    """Compare ERA5 daily temperature anomalies in 2024 and 2026."""
    source_url = (
        "https://sites.ecmwf.int/data/climatepulse/data/series/"
        "era5_daily_series_2t_global.csv"
    )
    tls_context = ssl.create_default_context(cafile=certifi.where())
    with urlopen(source_url, context=tls_context, timeout=30) as response:
        data = pd.read_csv(response, comment="#")

    required_columns = {"date", "ano_91-20"}
    missing_columns = required_columns.difference(data.columns)
    if missing_columns:
        raise ValueError(
            "ERA5 source is missing required columns: "
            f"{', '.join(sorted(missing_columns))}"
        )

    data = data.loc[:, ["date", "ano_91-20"]].copy()
    data["date"] = pd.to_datetime(data["date"], errors="raise")
    data["ano_91-20"] = pd.to_numeric(data["ano_91-20"], errors="raise")
    data = (
        data.dropna(subset=["date", "ano_91-20"])
        .sort_values("date")
        .drop_duplicates(subset="date", keep="last")
    )
    day_numbers = data["date"].dt.dayofyear.to_numpy(dtype=float)
    leap_years = data["date"].dt.is_leap_year.to_numpy()
    months = data["date"].dt.month.to_numpy()
    days = data["date"].dt.day.to_numpy()
    day_numbers[leap_years & (months > 2)] -= 1
    day_numbers[leap_years & (months == 2) & (days == 29)] -= 0.5
    data["temperature"] = data["ano_91-20"] + daily_temperature_offset(day_numbers)
    latest_era5_date = data["date"].iloc[-1]
    latest_era5_temp = data["temperature"].iloc[-1]
    temp_last_10_days = data["temperature"].tail(10).mean()
    temp_last_30_days = data["temperature"].tail(30).mean()
    temp_last_90_days = data["temperature"].tail(90).mean()
    temp_last_180_days = data["temperature"].tail(180).mean()
    temp_last_365_days = data["temperature"].tail(365).mean()
    data["year"] = data["date"].dt.year

    fig, ax = plt.subplots(figsize=(13, 7))
    reference_year = 2001
    reference_dates = pd.date_range(
        f"{reference_year}-01-01", f"{reference_year}-12-31", freq="D"
    )

    year_series = {}
    for year, color in ((2024, "blue"), (2026, "red")):
        year_data = data.loc[data["year"] == year].copy()
        if year_data.empty:
            plt.close(fig)
            raise ValueError(f"error702 ERA5 source contains no valid records for {year}")

        # Map month/day onto the same non-leap calendar so both years align.
        year_data = year_data.loc[
            ~((year_data["date"].dt.month == 2) & (year_data["date"].dt.day == 29))
        ].copy()
        year_data["calendar_date"] = pd.to_datetime(
            {
                "year": reference_year,
                "month": year_data["date"].dt.month,
                "day": year_data["date"].dt.day,
            },
            errors="raise",
        )
        daily_offsets = daily_temperature_offset(
            year_data["calendar_date"].dt.dayofyear
        )
        year_data["temperature"] = year_data["ano_91-20"] + daily_offsets
        year_series[year] = year_data.loc[
            :, ["calendar_date", "date", "temperature"]
        ].rename(
            columns={
                "date": f"source_date_{year}",
                "temperature": f"temperature_{year}",
            }
        )
        ax.plot(
            year_data["calendar_date"],
            year_data["temperature"],
            color=color,
            linewidth=1.8,
            label=str(year)+ " daily era5 temperature anomaly ",
        )

    if frame8_dots > 15: # no work just an orange arrow
        son_2026_data = data.loc[
            data["date"].between("2026-09-01", "2026-11-30")
        ]
        if len(son_2026_data) != 91:
            plt.close(fig)
            raise ValueError(
                "ERA5 data must contain all 91 days of SON 2026 to plot its arrow"
            )
        son_2026_mean = son_2026_data["temperature"].mean()
        ax.annotate(
            "",
            xy=(pd.Timestamp(f"{reference_year}-01-15"), 2.2),
            xytext=(pd.Timestamp(f"{reference_year}-10-16"), son_2026_mean),
            arrowprops={"arrowstyle": "->", "color": "orange", "lw": 2},
            zorder=6,
        )

    comparison = (
        year_series[2024]
        .merge(year_series[2026], on="calendar_date", how="inner")
        .sort_values("calendar_date")
    )
    if comparison.empty:
        plt.close(fig)
        raise ValueError("error704 ERA5 data has no matching calendar days for 2024 and 2026")

    ax.fill_between(
        comparison["calendar_date"],
        comparison["temperature_2024"],
        comparison["temperature_2026"],
        where=(
            comparison["temperature_2026"]
            < comparison["temperature_2024"]
        ),
        interpolate=True,
        color="lightblue",
        alpha=0.5,
        label="2026 below 2024 era5 temperature",
        zorder=0,
    )
    ax.fill_between(
        comparison["calendar_date"],
        comparison["temperature_2024"],
        comparison["temperature_2026"],
        where=(
            comparison["temperature_2026"]
            > comparison["temperature_2024"]
        ),
        interpolate=True,
        color="lightcoral",
        alpha=0.5,
        label="2026 above 2024 era5 temperature",
        zorder=0,
    )

    comparison["cumulative_difference"] = (
        # comparison["temperature_2026"] - comparison["temperature_2024"]
        comparison["temperature_2024"] - comparison["temperature_2026"]
    ).cumsum()


    ax_sum = ax.twinx()
    
    ax_sum.plot(
        comparison["calendar_date"],
        comparison["cumulative_difference"],
        color="green",
        linestyle="--",
        linewidth=0.8,
        label="Cumulative 2024 - 2026 difference",
    )
    # frame7.100 scale the sum 
    ax_sum.set_ylim(0, 40)
    ax_sum.set_ylabel("Cumulative temperature difference (2024-2026)", color="green")
    ax_sum.tick_params(axis="y", labelcolor="green")

    ax.set_xlim(reference_dates[0], reference_dates[-1])

    ax.set_ylim(1.1, 2.4)

    ax.set_xlabel("Calendar Day", fontsize=14)

    ax.set_ylabel("Temperature Anomaly in °C", fontsize=14)

    if frame_id_all > 6:   # frame_id_all = 12 # write frame number on left upper corner
      ax.set_title(
        "frame7 Daily ERA5 temperature anomaly: 2024 and 2026",
        loc="left",
        x=-0.05,
        fontsize=18,
        pad=20,
        )
    else:
       ax.set_title(
        "Daily ERA5 temperature anomaly: 2024 and 2026",
        loc="left",
        x=-0.05,
        fontsize=18,
        pad=20,
       )
    ax.xaxis.set_major_locator(mdates.MonthLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%d-%b"))
    ax.yaxis.set_major_locator(MultipleLocator(0.2))
    ax.grid(True, which="major", alpha=0.3)
    latest = comparison.iloc[-1]
    year_end_2026 = pd.Timestamp("2026-12-31")
    remaining_days_2026 = max(
        (year_end_2026 - latest["source_date_2026"]).days,
        0,
    )
    cumulative_difference_per_remaining_day_2026 = (
        latest["cumulative_difference"] / remaining_days_2026
        if remaining_days_2026 > 0
        else float("nan")
    )

    latest_label = (
        f"{latest['source_date_2026']:%Y-%m-%d}:"
        f" {latest['temperature_2026']:.3f} °C"
        f" difference: {latest['cumulative_difference']:.1f}"
    )

    ###########################################################
    # frame7.200 plot text right inside
    ax.annotate(
        latest_label,
        xy=(0, 0),
        xycoords="axes fraction",
        xytext=(0.65, 0.1),
        textcoords="axes fraction",
        ha="left",
        va="top",
        fontsize=12,
        color="green",
        bbox={
            "facecolor": "white",
            "alpha": 0.85,
            "edgecolor": "0.5",
            "boxstyle": "round,pad=0.3",
        },
        zorder=10,
    )
    lines, labels = ax.get_legend_handles_labels()
    sum_lines, sum_labels = ax_sum.get_legend_handles_labels()
    ax.legend(lines + sum_lines, labels + sum_labels, loc="upper left")
    fig.autofmt_xdate()
    fig.tight_layout()

    
    


    # frame7.300 print
    if print_debug > 8:
        # print()
        print("                             frame7.300   ")
        print(f"Remaining days in 2026: {remaining_days_2026}")
        print(
            "Latest cumulative difference / remaining days in 2026: "
            f"{latest['cumulative_difference']:.3f} / {remaining_days_2026} = "
            f"{cumulative_difference_per_remaining_day_2026:.3f} °C/day"
        )
        # print(             "2026 date   2026 temp  2024 temp  "
        #    "cumulative difference"         )
        print(    "2026 date    temp    temp   cumulative"     )
        print(
                    "     date    2026    2024"
                    "   difference"
                )
        for row in comparison.head(3).itertuples(index=False):
            print(
                f"{row.source_date_2026:%Y-%m-%d}  "
                #f"{row.source_date_2024:%Y-%m-%d}  "
                f"{row.temperature_2026:6.3f}  "
                f"{row.temperature_2024:6.3f}  "
                f"{row.cumulative_difference:7.3f}")

        for row in comparison.tail(255).itertuples(index=False):
            print(
                f"{row.source_date_2026:%Y-%m-%d}  "
                #f"{row.source_date_2024:%Y-%m-%d}  "
                f"{row.temperature_2026:6.3f}  "
                f"{row.temperature_2024:6.3f}  "
                f"{row.cumulative_difference:7.3f}"
            )

    



    # frame7.350 plot text_plot_line1
    fig.text(
        0.01, # x
        -0.01,  # y
        f"The last era5 data {latest_era5_date:%Y-%m-%d} "
        f"has a temperature of {latest_era5_temp:.3f}°C.  "
        f"The era5_year_2024 is warmer than the era5_year_2026.  ",
        ha="left",
        fontsize=11,
    )
    # frame7.360 plot text_plot_line2
    fig.text(
        0.01, # x
        -0.055,  # y
        f"{remaining_days_2026} days left this year. "
        f"Latest cumulative difference / remaining days in 2026: "
        f"{latest['cumulative_difference']:.3f} / {remaining_days_2026} = "
        f"{cumulative_difference_per_remaining_day_2026:.3f} °C/day to make 2026 warmest era5 year."
        ,
        ha="left",
        fontsize=11,
    )



    # frame7.370 plot text_plot_line3
    fig.text(
        0.01, # x
        -0.1,  # y
        f"{latest_era5_date:%Y-%m-%d} "
        f"Temperature={latest_era5_temp:.3f}°C  "
        f"Last 10days={temp_last_10_days:.3f}°C  "
        f"30d={temp_last_30_days:.3f}°C  "
        f"90d={temp_last_90_days:.3f}°C  "
        f"180d={temp_last_180_days:.3f}°C  "
        f"last year={temp_last_365_days:.3f}°C",
        ha="left",
        fontsize=11,
    )


    # frame7.380  text_plot_line4
    text_line4 = (f"       https://thomas1960.substack.com/ "
                  f"   "
                  f"     https://github.com/Boettcher1960/5_CO2_EEI_T"
                  f"                  frame8"
                  f" " )

    # frame7.390  text_print_line 4  lry = -0.34     tr2y = -.26  tr4y = -.40
    lry = -0.36
    ax.text(-0.08, lry , text_line4, color="black", fontname="Arial", fontsize=12,
            transform=ax.transAxes)

    plt.show()
    # frame7.323 save on desktop
    save_png5(fig)

    if frame_save > 1:
        main_save_file(fig, "temp/", "frame7_era5_temp_2024_2026.png")

    plt.close(fig)
    # frame7.end of function






def generate_copernicus_daily_offsets(output_csv="copernicus_era5_daily_offsets_1850_1900.csv"):
    """
    Erzeugt die täglichen ERA5-Offsets (1991-2020 -> 1850-1900) nach C3S-Fourier-Formel
    für ein 365-Tage-Jahr sowie den 29. Februar und speichert sie als CSV.
    """
    # 1. Reguläres 365-Tage-Jahr (Referenzjahr 2023 ohne Schalttag)
    dates_365 = pd.date_range("2023-01-01", "2023-12-31", freq="D")
    n = np.arange(1, 366)
    
    # Offizielle C3S Fourier-Anpassung (1. Harmonische)
    offsets = (
        0.88
        + 0.05 * np.sin(2 * np.pi * (n - 0.5) / 365.0)
        + 0.07 * np.cos(2 * np.pi * (n - 0.5) / 365.0)
    )
    
    df_365 = pd.DataFrame({
        "day_of_year_365": n,
        "month": dates_365.month,
        "day": dates_365.day,
        "month_day": dates_365.strftime("%m-%d"),
        "offset_c": np.round(offsets, 4)
    })
    
    # 2. 29. Februar als Mittelwert aus 28. Feb (n=59) und 1. März (n=60) ergänzen
    feb28_val = df_365.loc[df_365["month_day"] == "02-28", "offset_c"].values[0]
    mar01_val = df_365.loc[df_365["month_day"] == "03-01", "offset_c"].values[0]
    
    feb29_row = pd.DataFrame({
        "day_of_year_365": [np.nan],
        "month": [2],
        "day": [29],
        "month_day": ["02-29"],
        "offset_c": [round((feb28_val + mar01_val) / 2.0, 4)]
    })
    
    df_full = pd.concat([df_365, feb29_row], ignore_index=True)
    df_full = df_full.sort_values(["month", "day"]).reset_index(drop=True)
    
    df_full.to_csv(output_csv, index=False)
    print(f"CSV erfolgreich gespeichert: {output_csv} ({len(df_full)} Einträge)")
    return df_full


def generate_copernicus_daily_offsets(output_csv="copernicus_era5_daily_offsets_1850_1900.csv"):
    """
    Erzeugt die täglichen ERA5-Offsets (1991-2020 -> 1850-1900) nach C3S-Fourier-Formel
    für ein 365-Tage-Jahr sowie den 29. Februar und speichert sie als CSV.
    """
    # 1. Reguläres 365-Tage-Jahr (Referenzjahr 2023 ohne Schalttag)
    dates_365 = pd.date_range("2023-01-01", "2023-12-31", freq="D")
    n = np.arange(1, 366)
    
    # Offizielle C3S Fourier-Anpassung (1. Harmonische)
    offsets = (
        0.88
        + 0.05 * np.sin(2 * np.pi * (n - 0.5) / 365.0)
        + 0.07 * np.cos(2 * np.pi * (n - 0.5) / 365.0)
    )
    df_365 = pd.DataFrame({
        "day_of_year_365": n,
        "month": dates_365.month,
        "day": dates_365.day,
        "month_day": dates_365.strftime("%m-%d"),
        "offset_c": np.round(offsets, 4)
    })
    
    # 2. 29. Februar als Mittelwert aus 28. Feb (n=59) und 1. März (n=60) ergänzen
    feb28_val = df_365.loc[df_365["month_day"] == "02-28", "offset_c"].values[0]
    mar01_val = df_365.loc[df_365["month_day"] == "03-01", "offset_c"].values[0]
    
    feb29_row = pd.DataFrame({
        "day_of_year_365": [np.nan],
        "month": [2],
        "day": [29],
        "month_day": ["02-29"],
        "offset_c": [round((feb28_val + mar01_val) / 2.0, 4)]
    })
    
    df_full = pd.concat([df_365, feb29_row], ignore_index=True)
    df_full = df_full.sort_values(["month", "day"]).reset_index(drop=True)
    df_full.to_csv(output_csv, index=False)
    print(f"CSV erfolgreich gespeichert: {output_csv} ({len(df_full)} Einträge)")
    return df_full


def convert_era5_to_preindustrial(era5_csv, 
                                  date_col="date", 
                                  anomaly_col="anomaly_1991_2020", 
                                  output_csv="era5_1850_1900.csv"):
    """
    Rechnet eine bestehende ERA5-CSV (Anomalien relativ zu 1991-2020)
    tagesgenau auf die Referenzperiode 1850-1900 um.
    """
    offsets_df = generate_copernicus_daily_offsets()
    offset_map = dict(zip(offsets_df["month_day"], offsets_df["offset_c"]))

    df = pd.read_csv(era5_csv)
    df[date_col] = pd.to_datetime(df[date_col])
    df["month_day"] = df[date_col].dt.strftime("%m-%d")
    
    # Offset zuordnen und auf die 1991-2020-Anomalie addieren
    df["offset_1850_1900"] = df["month_day"].map(offset_map)
    df["anomaly_1850_1900"] = (df[anomaly_col] + df["offset_1850_1900"]).round(3)
    
    df.drop(columns=["month_day"]).to_csv(output_csv, index=False)
    print(f"Umrechnung abgeschlossen: {output_csv}")
    return df
