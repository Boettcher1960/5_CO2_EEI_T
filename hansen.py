"""Independent Hansen-style ERA5 frame8 implementation."""

import ssl
from urllib.request import urlopen

import certifi
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import MultipleLocator

from config import *
from data_processing import daily_temperature_offset


def plot_hansen_seasonal_means(
    ax, input_csv="temp/era5.csv", season_mode=None
):
    """Overlay the configured offset-adjusted seasonal means on an axis."""
    if season_mode is None:
        season_mode = frame8_seasons
    if season_mode not in (0, 1, 2, 4):
        raise ValueError(f"Unsupported frame8_seasons value: {season_mode!r}")
    if season_mode == 0:
        return {}

    data = pd.read_csv(input_csv, usecols=["date", "ano_91-20"])
    data["date"] = pd.to_datetime(data["date"], errors="raise")
    data["ano_91-20"] = pd.to_numeric(data["ano_91-20"], errors="raise")
    data = data.dropna(subset=["date", "ano_91-20"]).sort_values("date")

    day_numbers = data["date"].dt.dayofyear.to_numpy(dtype=float)
    leap_years = data["date"].dt.is_leap_year.to_numpy()
    months = data["date"].dt.month.to_numpy()
    days = data["date"].dt.day.to_numpy()
    day_numbers[leap_years & (months > 2)] -= 1
    day_numbers[leap_years & (months == 2) & (days == 29)] -= 0.5
    data["temperature"] = data["ano_91-20"] + daily_temperature_offset(day_numbers)

    season_specs = (
        ("SON", (9, 10, 11), 9, 1, 12, 1, 10, 16, "#c98949"),
        ("DJF", (12, 1, 2), 12, 1, 3, 1, 1, 15, "blue"),
        ("MAM", (3, 4, 5), 3, 1, 6, 1, 4, 15, "lightgreen"),
        ("JJA", (6, 7, 8), 6, 1, 9, 1, 7, 16, "red"),
    )
    summaries = {}
    for name, season_months, start_month, start_day, end_month, end_day, mid_month, mid_day, color in season_specs:
        season_data = data.loc[data["date"].dt.month.isin(season_months)].copy()
        season_data["season_year"] = season_data["date"].dt.year
        if name == "DJF":
            season_data["season_year"] += season_data["date"].dt.month.eq(12).astype(int)

        summary = (
            season_data.groupby("season_year")
            .agg(mean_temperature=("temperature", "mean"), day_count=("date", "nunique"))
            .reset_index()
        )
        expected_days = {
            year: (
                pd.Timestamp(year=year, month=end_month, day=end_day)
                - pd.Timestamp(
                    year=year - (1 if name == "DJF" else 0),
                    month=start_month,
                    day=start_day,
                )
            ).days
            for year in summary["season_year"]
        }
        summary = summary.loc[
            summary.apply(
                lambda row: row["day_count"] == expected_days[row["season_year"]],
                axis=1,
            )
        ].copy()
        summary["season_date"] = pd.to_datetime(
            {
                "year": summary["season_year"],
                "month": mid_month,
                "day": mid_day,
            }
        )
        days_in_year = np.where(summary["season_date"].dt.is_leap_year, 366, 365)
        summary["decimal_date"] = (
            summary["season_date"].dt.year
            + summary["season_date"].dt.dayofyear / days_in_year
        )
        summaries[name] = summary

    if season_mode == 1:
        annual_summary = (
            data.assign(season_year=data["date"].dt.year)
            .groupby("season_year")
            .agg(mean_temperature=("temperature", "mean"), day_count=("date", "nunique"))
            .reset_index()
        )
        expected_annual_days = {
            year: (
                pd.Timestamp(year=year + 1, month=1, day=1)
                - pd.Timestamp(year=year, month=1, day=1)
            ).days
            for year in annual_summary["season_year"]
        }
        annual_summary = annual_summary.loc[
            annual_summary.apply(
                lambda row: row["day_count"]
                == expected_annual_days[row["season_year"]],
                axis=1,
            )
        ].copy()
        annual_summary["season_date"] = pd.to_datetime(
            {"year": annual_summary["season_year"], "month": 7, "day": 1}
        )
        days_in_year = np.where(
            annual_summary["season_date"].dt.is_leap_year, 366, 365
        )
        annual_summary["decimal_date"] = (
            annual_summary["season_date"].dt.year
            + annual_summary["season_date"].dt.dayofyear / days_in_year
        )
        ax.plot(
            annual_summary["decimal_date"],
            annual_summary["mean_temperature"],
            color="black",
            linewidth=0.8,
            zorder=7,
        )
        ax.scatter(
            annual_summary["decimal_date"],
            annual_summary["mean_temperature"],
            color="black",
            marker="s",
            s=49,
            edgecolors="black",
            zorder=8,
        )
        return {"ANN": annual_summary}

    selected_names = ("SON", "DJF") if season_mode == 2 else ("SON", "DJF", "MAM", "JJA")
    season_colors = {spec[0]: spec[-1] for spec in season_specs}
    selected_summaries = {name: summaries[name] for name in selected_names}
    for name, summary in selected_summaries.items():
        ax.scatter(
            summary["decimal_date"],
            summary["mean_temperature"],
            color=season_colors[name],
            marker="s",
            s=49,
            edgecolors="black",
            zorder=8,
        )

    seasonal_line = pd.concat(
        [
            summary[["decimal_date", "mean_temperature"]]
            for summary in selected_summaries.values()
        ],
        ignore_index=True,
    ).sort_values("decimal_date")
    ax.plot(
        seasonal_line["decimal_date"],
        seasonal_line["mean_temperature"],
        color="black",
        linewidth=0.8,
        zorder=7,
    )
    return selected_summaries



###########################################################################
#   frame8    hansen_era5_frame8
###########################################################################
# frame8 = 365  # 365-day ERA5 running mean with SON seasonal means 365, 730, 1095, 1461
# frame_save = 7  # 0=no save 4=save png desktop    5=save csv  12 = figure{frame1}_EEI_T.png
# frame_headline = "Temperature Anomaly (running 365 day average) proves Hansen physics is correct"  # 0=no headline 1=print headline 2=print headline with figure number
# frame_headline = "0"
# figure_number  = 0 # 0,1,4 write figure 4 in the headline for substack
#
# x_frame8_min = 2006   # 2005   2000
# x_frame8_max = 2027   # 2028   2065
# y_808min     = 0.5 # manimum 0.5°C for frame 8
# y_808max     = 2.4 # maximum 2.4°C for frame 8
# c800 = "blue"
# c801="#111bcb" # color in frmame 8
# c802="#c909c9ec" # color in frmame 8
# figure_number = 9 # write figure 9 and use the 48 month averaging
# frame8_dots = 12 # 11 last 14 days dots. 8 warmest day , 9 november
###########################################################################
def hansen_era5_frame8():
    """Fetch ERA5 data and plot its 365-day mean with seasonal means."""
    source_url = (
        "https://sites.ecmwf.int/data/climatepulse/data/series/"
        "era5_daily_series_2t_global.csv"
    )
    if frame8_seasons not in (0, 1, 2, 4, 7):
        raise ValueError(
            "frame8_seasons must be 0, 1, 2, or 4; "
            f"got {frame8_seasons!r}"
        )
    output_csv = "temp/frame8_ERA5.csv"
    output_plot = "temp/frame8_era5_temperature.png"
    # output_plot2 = "temp/figure6_era5.png"
    # x_frame8_min = 2000 from config.py
    # x_frame8_max = 2050
    # frame8.10 consider 1461 days consider 4 years
    rolling_rows = frame8
    x_frame8_start = pd.Timestamp(x_frame8_min)
    x_frame8_end = pd.Timestamp(x_frame8_max)
    if x_frame8_start > x_frame8_end:
        raise ValueError("x_frame8_min must be on or before x_frame8_max")
    fit_origin_year = x_frame8_start.year

    # frame8.11 error 
    if not isinstance(rolling_rows, int) or rolling_rows < 1:
        raise ValueError(f"error 801 frame8 must be a positive integer; got {rolling_rows!r}")

    # frame8.13 The source has descriptive comment lines before the CSV header.
    tls_context = ssl.create_default_context(cafile=certifi.where())
    # frame8.14 open the file sites.ecmwf.int/data/climatepulse/data/series/
    # frame8.15               copy the contents to data field
    with urlopen(source_url, context=tls_context, timeout=30) as response:
        data = pd.read_csv(response, comment="#")
    # frame8.16 read all columns
    required_columns = {"date", "2t", "clim_91-20", "ano_91-20"}

    missing_columns = required_columns.difference(data.columns)
    # frame8.18 error  if one column is missing
    if missing_columns:
        raise ValueError(
            f"error 802 ERA5 source is missing required columns: {', '.join(sorted(missing_columns))}"
        )
    # frame8.20 copy data to
    data = data.loc[:, ["date", "2t", "clim_91-20", "ano_91-20"]].copy()
    data["date"] = pd.to_datetime(data["date"], errors="raise")
    # frame8.22 sort the data field
    for column in ("2t", "clim_91-20", "ano_91-20"):
        data[column] = pd.to_numeric(data[column], errors="raise")
    # frame8.23
    data = (
        data.dropna(subset=["date", "2t", "clim_91-20", "ano_91-20"])
        .sort_values("date")
        .reset_index(drop=True)
    )
    # frame8.25 error
    if data.empty:
        raise ValueError("error 803 ERA5 source contains no valid daily temperature records")
    # frame8.26 
    day_numbers = data["date"].dt.dayofyear.to_numpy(dtype=float)
    leap_years = data["date"].dt.is_leap_year.to_numpy()
    months = data["date"].dt.month.to_numpy()
    days = data["date"].dt.day.to_numpy()
    day_numbers[leap_years & (months > 2)] -= 1
    day_numbers[leap_years & (months == 2) & (days == 29)] -= 0.5
    data["daily_offset"] = daily_temperature_offset(day_numbers)
    data["temperature"] = data["ano_91-20"] + data["daily_offset"]
    # frame8.40 son september october november data
    son_data = data.loc[data["date"].dt.month.isin((9, 10, 11))].copy()
    # frame8.42 make new column in son_data
    son_data["season_year"] = son_data["date"].dt.year
    # frame8.43
    son_summary = (
        son_data.groupby("season_year")
        .agg(
            mean_temperature=("temperature", "mean"),
            day_count=("date", "nunique"),
        )
        .loc[lambda summary: summary["day_count"] == 91]
        .reset_index()
        .rename(columns={"season_year": "year"})
    )
    # frame8.47 error
    if son_summary.empty:
        raise ValueError("ERA5 data contains no complete September-November seasons")
    # frame8.48 
    son_summary["season_date"] = pd.to_datetime(
        {"year": son_summary["year"], "month": 10, "day": 16}
    )
    # frame8.50 print son september october november data
    print("SON seasonal mean temperature anomaly:")
    for season in son_summary.itertuples(index=False):
        if season.mean_temperature > 1:
           print(f"{season.year}: {season.mean_temperature:.3f} °C")

    djf_data = data.loc[data["date"].dt.month.isin((12, 1, 2))].copy()
    djf_data["season_year"] = (
        djf_data["date"].dt.year + djf_data["date"].dt.month.eq(12).astype(int)
    )
    djf_summary = (
        djf_data.groupby("season_year")
        .agg(
            mean_temperature=("temperature", "mean"),
            day_count=("date", "nunique"),
        )
        .reset_index()
    )
    expected_djf_days = {
        year: (
            pd.Timestamp(year=year, month=3, day=1)
            - pd.Timestamp(year=year - 1, month=12, day=1)
        ).days
        for year in djf_summary["season_year"]
    }
    djf_summary = djf_summary.loc[
        djf_summary.apply(
            lambda season: season["day_count"]
            == expected_djf_days[season["season_year"]],
            axis=1,
        )
    ].rename(columns={"season_year": "year"})
    djf_summary["season_date"] = pd.to_datetime(
        {"year": djf_summary["year"], "month": 1, "day": 15}
    )
    print("DJF seasonal mean temperature anomaly:")
    for season in djf_summary.itertuples(index=False):
        if season.mean_temperature > 1:
            print(f"{season.year}: {season.mean_temperature:.3f} °C")

    mam_data = data.loc[data["date"].dt.month.isin((3, 4, 5))].copy()
    mam_data["season_year"] = mam_data["date"].dt.year
    mam_summary = (
        mam_data.groupby("season_year")
        .agg(
            mean_temperature=("temperature", "mean"),
            day_count=("date", "nunique"),
        )
        .loc[lambda summary: summary["day_count"] == 92]
        .reset_index()
        .rename(columns={"season_year": "year"})
    )
    mam_summary["season_date"] = pd.to_datetime(
        {"year": mam_summary["year"], "month": 4, "day": 15}
    )
    print("MAM seasonal mean temperature anomaly:")
    for season in mam_summary.itertuples(index=False):
        if season.mean_temperature > 1:
            print(f"{season.year}: {season.mean_temperature:.3f} °C")

    jja_data = data.loc[data["date"].dt.month.isin((6, 7, 8))].copy()
    jja_data["season_year"] = jja_data["date"].dt.year
    jja_summary = (
        jja_data.groupby("season_year")
        .agg(
            mean_temperature=("temperature", "mean"),
            day_count=("date", "nunique"),
        )
        .loc[lambda summary: summary["day_count"] == 92]
        .reset_index()
        .rename(columns={"season_year": "year"})
    )
    jja_summary["season_date"] = pd.to_datetime(
        {"year": jja_summary["year"], "month": 7, "day": 16}
    )
    print("JJA seasonal mean temperature anomaly:")
    for season in jja_summary.itertuples(index=False):
        if season.mean_temperature > 1:
            print(f"{season.year}: {season.mean_temperature:.3f} °C")

    annual_summary = pd.DataFrame()
    if frame8_seasons == 1:
        annual_summary = (
            data.assign(season_year=data["date"].dt.year)
            .groupby("season_year")
            .agg(
                mean_temperature=("temperature", "mean"),
                day_count=("date", "nunique"),
            )
            .reset_index()
        )
        expected_annual_days = {
            year: (
                pd.Timestamp(year=year + 1, month=1, day=1)
                - pd.Timestamp(year=year, month=1, day=1)
            ).days
            for year in annual_summary["season_year"]
        }
        annual_summary = annual_summary.loc[
            annual_summary.apply(
                lambda year: year["day_count"]
                == expected_annual_days[year["season_year"]],
                axis=1,
            )
        ].rename(columns={"season_year": "year"})
        annual_summary["season_date"] = pd.to_datetime(
            {"year": annual_summary["year"], "month": 7, "day": 1}
        )

    requested_seasons = (
        ("SON", 1997, son_summary),
        ("DJF", 1998, djf_summary),
        ("SON", 2015, son_summary),
        ("DJF", 2016, djf_summary),
        ("SON", 2026, son_summary),
    )
    requested_season_values = []
    for season_name, season_year, summary in requested_seasons:
        season_value = summary.loc[summary["year"] == season_year, "mean_temperature"]
        if season_value.empty:
            raise ValueError(
                f"ERA5 data does not contain a complete {season_name} {season_year} season"
            )
        requested_season_values.append(
            (season_name, season_year, season_value.iloc[0])
        )

    # frame8.26 interface the lastest date
    latest_era5_date = data["date"].max()
    # temp_last_1_day = data["date"].max()
    # frame8.27 interface the latest temperature value
    latest_era5_temp = data["temperature"].iloc[-1]
    last_14_days = data.tail(14).copy()
    temp_last_10_days = data["temperature"].tail(10).mean()
    temp_last_30_days = data["temperature"].tail(30).mean()
    temp_last_90_days = data["temperature"].tail(90).mean()
    temp_last_180_days = data["temperature"].tail(180).mean()
    temp_last_365_days = data["temperature"].tail(365).mean()
    # frame8.28 leap year has 366 days
    days_in_year = np.where(data["date"].dt.is_leap_year, 366, 365)
    # frame8.29 digital year
    data["digital_date"] = (
        data["date"].dt.year + data["date"].dt.dayofyear / days_in_year
    )
    # frame8.30 Calculate the backward rolling average
    # frame8.31 use daily temperatures with the seasonal offset applied
    # frame8.32 result is stored in column T_average
    data["T_average"] = data["temperature"].rolling(
        window=rolling_rows, # 4 years rolling average
        min_periods=rolling_rows,
    ).mean()
    # frame8.33 copy column "T_average" to column "T_average"
    data["temp_average"] = data["T_average"]
    if (
        not isinstance(frame5_days_linear_fit, int)
        or frame5_days_linear_fit < 2
    ):
        raise ValueError(
            "frame5_days_linear_fit must be an integer of at least 2; "
            f"got {frame5_days_linear_fit!r}"
        )
    # frame8.35
    linear_fit2_data = data.loc[data["temp_average"].notna()].tail(
        frame5_days_linear_fit
    )
    # frame8.36 Error
    if len(linear_fit2_data) < 2:
        raise ValueError(
            "Error_806: At least two valid rolling-average rows are required for "
            f"linear fit2; got {len(linear_fit2_data)}"
        )
    # frame8.37
    linear_fit2_x = linear_fit2_data["digital_date"] - fit_origin_year
    # frame8.38
    linear_fit2_coefficients = np.polyfit(
        linear_fit2_x, linear_fit2_data["temp_average"], 1
    )
    # frame8.40 calculate the decadial temperature change
    temp_linear2_decade = float(linear_fit2_coefficients[0] * 10)
    # frame8.41
    linear_fit2_year_coefficients = np.array(
        [
            linear_fit2_coefficients[0],
            linear_fit2_coefficients[1]
            - linear_fit2_coefficients[0] * fit_origin_year,
        ]
    )
    # frame8.43
    linear_fit2_crossing_year = (
        fit_origin_year
        + (2.0 - linear_fit2_coefficients[1]) / linear_fit2_coefficients[0]
        if linear_fit2_coefficients[0] > 0
        else float("nan")
    )
    # frame8.45
    latest_era5_digital_year = data["digital_date"].iloc[-1]
    # frame8.46
    year_pass_2C_linear2 = (
        float(linear_fit2_crossing_year)
        if linear_fit2_crossing_year > latest_era5_digital_year
        else float("nan")
    )
    # frame8.47
    linear_fit2_values = np.polyval(
        linear_fit2_coefficients, linear_fit2_x
    )
    # frame8.48
    linear_fit2_total_sum_squares = np.sum(
        (linear_fit2_data["temp_average"] - linear_fit2_data["temp_average"].mean()) ** 2
    )
    # frame8.50
    linear_fit2_r_squared = (
        1
        - np.sum((linear_fit2_data["temp_average"] - linear_fit2_values) ** 2)
        / linear_fit2_total_sum_squares
        if linear_fit2_total_sum_squares > 0
        else float("nan")
    )

    # frame8.54  Fit only valid smoothed observations within the requested fitting period.
    fit_data = data.loc[
        data["date"].between(x_frame8_start, x_frame8_end)
        & data["temp_average"].notna()
    ].copy()
    # frame8.58 error 507
    if len(fit_data) < 3:
        raise ValueError(
            f"error 507 At least three valid {rolling_rows}-row averages from "
            f"{x_frame8_min} through {x_frame8_max} are required for fitting"
        )
    # frame8.60 length of data rows
    fit_x = fit_data["digital_date"] - fit_origin_year
    # frame8.61 quadratic_coefficients
    quadratic_coefficients = np.polyfit(fit_x, fit_data["temp_average"], 2)
    # frame8.65 Find the first upward 2°C crossing after the latest observation.
    threshold_roots = np.roots(
        [
            quadratic_coefficients[0],
            quadratic_coefficients[1],
            quadratic_coefficients[2] - 2.0,
        ]
    )
    # frame8.66
    latest_fit_x = data["digital_date"].iloc[-1] - fit_origin_year
    # frame8.67
    future_upward_roots = [
        root.real
        for root in threshold_roots
        if np.isclose(root.imag, 0)
        and root.real > latest_fit_x
        and 2 * quadratic_coefficients[0] * root.real
        + quadratic_coefficients[1] > 0
    ]
    # frame8.68
    year_pass_2C_quadratic = (
        float(min(future_upward_roots) + fit_origin_year)
        if future_upward_roots
        else float("nan")
    )
    # frame8.70
    threshold_roots_1C7 = np.roots(
        [
            quadratic_coefficients[0],
            quadratic_coefficients[1],
            quadratic_coefficients[2] - 1.7,
        ]
    )
    # frame8.72
    future_upward_roots_1C7 = [
        root.real
        for root in threshold_roots_1C7
        if np.isclose(root.imag, 0)
        and root.real > latest_fit_x
        and 2 * quadratic_coefficients[0] * root.real
        + quadratic_coefficients[1] > 0
    ]
    # frame8.74
    year_pass_1C7_quadratic = (
        float(min(future_upward_roots_1C7) + fit_origin_year)
        if future_upward_roots_1C7
        else float("nan")
    )
    # frame8.76
    threshold_roots_2C5 = np.roots(
        [
            quadratic_coefficients[0],
            quadratic_coefficients[1],
            quadratic_coefficients[2] - 2.5,
        ]
    )
    # frame8.78
    future_upward_roots_2C5 = [
        root.real
        for root in threshold_roots_2C5
        if np.isclose(root.imag, 0)
        and root.real > latest_fit_x
        and 2 * quadratic_coefficients[0] * root.real
        + quadratic_coefficients[1] > 0
    ]
    # frame8.80
    year_pass_2C5_quadratic = (
        float(min(future_upward_roots_2C5) + fit_origin_year)
        if future_upward_roots_2C5
        else float("nan")
    )
    # frame8.82 linear_coefficients
    linear_coefficients = np.polyfit(fit_x, fit_data["temp_average"], 1)
    # frame8.83
    linear_year_coefficients = np.array(
        [
            linear_coefficients[0],
            linear_coefficients[1] - linear_coefficients[0] * fit_origin_year,
        ]
    )
    # frame8.85
    quadratic_year_coefficients = np.array(
        [
            quadratic_coefficients[0],
            quadratic_coefficients[1]
            - 2 * quadratic_coefficients[0] * fit_origin_year,
            quadratic_coefficients[0] * fit_origin_year**2
            - quadratic_coefficients[1] * fit_origin_year
            + quadratic_coefficients[2],
        ]
    )
    # frame8.87
    linear_crossing_year = (
        fit_origin_year + (2.0 - linear_coefficients[1]) / linear_coefficients[0]
        if linear_coefficients[0] > 0
        else float("nan")
    )
    # frame8.88
    year_pass_2C_linear = (
        float(linear_crossing_year)
        if linear_crossing_year > latest_era5_digital_year
        else float("nan")
    )
    # frame8.90
    quadratic_fit = np.polyval(quadratic_coefficients, fit_x)
    # frame8.94
    linear_fit = np.polyval(linear_coefficients, fit_x)
    # frame8.95
    total_sum_squares = np.sum(
        (fit_data["temp_average"] - fit_data["temp_average"].mean()) ** 2
    )
    # frame8.97
    if total_sum_squares > 0:
        quadratic_r_squared = 1 - np.sum(
            (fit_data["temp_average"] - quadratic_fit) ** 2
        ) / total_sum_squares
        linear_r_squared = 1 - np.sum(
            (fit_data["temp_average"] - linear_fit) ** 2
        ) / total_sum_squares
    else:
        quadratic_r_squared = linear_r_squared = float("nan")

    # frame8.100 Save the source series and fitted values using the requested column order.
    output_data = data.loc[
        :, ["digital_date", "date", "2t", "clim_91-20", "ano_91-20"]
    ].copy()
    # frame8.103 Export the moving average of the ERA5 anomaly column.
    output_data["T_average"] = data["T_average"]
    # frame8.105
    output_data["linear_fit"] = np.nan
    # frame8.106
    output_data["quadratic_fit"] = np.nan
    # frame8.107
    all_fit_x = data["digital_date"] - fit_origin_year
    # frame8.108
    fit_rows = data["date"] >= x_frame8_start
    # frame8.110
    output_data.loc[fit_rows, "linear_fit"] = np.polyval(
        linear_coefficients, all_fit_x.loc[fit_rows]
    )
    # frame8.111
    output_data.loc[fit_rows, "quadratic_fit"] = np.polyval(
        quadratic_coefficients, all_fit_x.loc[fit_rows]
    )


    # frame8.115 Extend both fitted curves monthly to the requested end year.
    forecast_dates = pd.date_range(x_frame8_start, x_frame8_end, freq="MS")
    # frame8.116
    forecast_decimal_year = (
        forecast_dates.year
        + forecast_dates.dayofyear
        / np.where(forecast_dates.is_leap_year, 366, 365)
    )
    # frame8.118
    forecast_x = forecast_decimal_year - fit_origin_year
    # frame8.119
    forecast_quadratic_fit = np.polyval(quadratic_coefficients, forecast_x)
    # frame8.120
    forecast_linear_fit = np.polyval(linear_coefficients, forecast_x)
    # frame8.121
    forecast_fit2_mask = forecast_dates >= linear_fit2_data["date"].iloc[0]
    # frame8.122
    forecast_linear_fit2 = np.polyval(
        linear_fit2_coefficients, forecast_x[forecast_fit2_mask]
    )
    # frame8.123
    plot_data = data.loc[
        data["date"].between(x_frame8_start, x_frame8_end)
        & data["temp_average"].notna()
    ]
    # frame8.125
    average_plot_data = data.loc[data["T_average"].notna()]

    #######################################################
    # frame8.126  size of the figure 13 inch wide  7 inch high
    ########################################################
    fig, ax = plt.subplots(figsize=(13, 7))
    # frame8.127 upper legend  line1 and text for blue curve 1
    ax.plot(
        average_plot_data["date"],
        average_plot_data["T_average"],
        color="blue",
        linewidth=3, # for curve and legend
        label=f"Temperature moving average {rolling_rows}",
    )
    #######################################################
    #   like Hansen fig1g  https://www.columbia.edu/~jeh1/Data/Temperature/#fig1g
    # frame8.130 print black box for yearly average
    if frame8_seasons == 1:
        ax.plot(
            annual_summary["season_date"],
            annual_summary["mean_temperature"],
            color="black",
            linewidth=0.8,
            zorder=5,
        )
        ax.scatter(
            annual_summary["season_date"],
            annual_summary["mean_temperature"],
            color="black",
            marker="s",
            s=49,
            edgecolors="black",
            label="January-December annual mean",
            zorder=6,
        )
    # frame8.135 print box for seasonal averages
    # "SON" september october november
    elif frame8_seasons in (2, 4):
        season_series = [
            (son_summary, "SON", "#c98949"),
            (djf_summary, "DJF", "blue"),
        ]
        if frame8_seasons == 4:
            season_series.extend(
                [
                    (mam_summary, "MAM", "lightgreen"),
                    (jja_summary, "JJA", "red"),
                ]
            )
        seasonal_summary = pd.concat(
            [
                summary.assign(season=name)
                for summary, name, _ in season_series
            ],
            ignore_index=True,
        ).sort_values("season_date")
        ax.plot(
            seasonal_summary["season_date"],
            seasonal_summary["mean_temperature"],
            color="black",
            linewidth=0.8,
            zorder=5,
        )
        for _, name, color in season_series:
            season_plot = seasonal_summary.loc[
                seasonal_summary["season"] == name
            ]
            ax.scatter(
                season_plot["season_date"],
                season_plot["mean_temperature"],
                color=color,
                marker="s",
                s=49,
                edgecolors="black",
                label=f"{name} seasonal mean",
                zorder=6,
            )


    ########################################
    # frame8.150  blue box text ERA5 Temperature moving average
    blue_box = (
        # f"Super Duper El Nino 2027 0.5°C jump to 2°C +0.2°C"
        # f"\n"
        f"{temp_last_30_days:.3f} °C is the average temperature the last 30 days."
        f"\n"
        f"The blue curve below is the {rolling_rows}-day moving average."
    )
    # frame8.151  blue box4 plot
    ax.text(
        0.3,  # x   0....1 right
        0.8,  # y   0....1 top
        blue_box,
        transform=ax.transAxes,
        fontsize=12,
        va="top",
        color=c800,
        bbox={
            "facecolor": "white",
            "alpha": 0.9,
            "edgecolor": c800,
            "boxstyle": "round,pad=0.4",
            "linewidth": 2.3,        # optional: thicker border
        },
    )

    #######################################################
    # frame8.154  make a red arrow from     # SON_2015: 1.217 °C to
    #  DJF_2016: 1.540 °C    
    # 
    c154 = "orange"   
    if frame8_dots > 5:
        son_2015 = son_summary.loc[son_summary["year"] == 2015].iloc[0]
        djf_2016 = djf_summary.loc[djf_summary["year"] == 2016].iloc[0]
        ax.annotate(
            "",
            xy=(   djf_2016["season_date"], 
                   djf_2016["mean_temperature"]),
            xytext=(son_2015["season_date"], 
                    son_2015["mean_temperature"]),
            arrowprops={"arrowstyle": "->", 
            "color":c154, 
            "lw": 5,
            "mutation_scale": 30},  # <-- bigger arrowhead (default is ~10)
            zorder=2,
        )
    # frame8.156 texbox pointing to     # SON_2015 = 1.217 °C jump to 1.55 
    if frame8_dots > 4:
       ax.annotate(
        "2015 El Nino 0.3°C jump 1.22°C to 1.54°C",  # "Super El Nino 0.3°C jump to 1.55°C 2015",
        xy=(
            pd.Timestamp("2016-01-15"),   # x   0....1 right
            1.51,  # djf_2016
        ),
        xycoords="data",
        xytext=(
            0.03,  # x   0....1 right
            0.6), # y   0....1 top
        textcoords="axes fraction",
        ha="left", #  ha="center"
        va="center", # va="center"
        fontsize=12,
        color=c154, # color="pink"
        bbox={
            "boxstyle": "round,pad=0.4",
            "facecolor": "white",
            "edgecolor": c154,
            "alpha": 0.95,
        },
        arrowprops={"arrowstyle": "->", "color": c154, "lw": 2},
        zorder=15,
    )

    #######################################################
    # frame8.158  make a orange arrow from     # SON_2026: 1.813 °C to 2027-01-15
    # SON 2026 seasonal mean to 2.2°C on 2027-01-15
    c154 = "red"
    if frame8_dots > 5:
        son_2026 = son_summary.loc[son_summary["year"] == 2026].iloc[0]
        ax.annotate(
            "",
            xy=(pd.Timestamp("2027-01-15")  , 
                              2.2)          ,
            xytext=(son_2026["season_date"],
                    son_2026["mean_temperature"]),
            arrowprops={
                "arrowstyle": "->",
                "color": c154,
                "lw": 5,
                "mutation_scale": 30,
            },
            zorder=2,
        )
    # frame8.159 texbox pointing to     # SON_2015 = 1.217 °C jump to 1.55 
    if frame8_dots > 4:
       ax.annotate(
        f"Question: what temperature will 2027 reach ?"
        f"\n"
        f"2027 El Nino jump 1.8°C to x;  x= 2.2°C ?"        ,
        xy=(
            pd.Timestamp("2027-01-15"),   # x   0....1 right
            2.18,  # djf_2016
        ),
        xycoords="data",
        xytext=(
            0.4,  # x   0....1 right
            0.93), # y   0....1 top
        textcoords="axes fraction",
        ha="left", #  ha="center"
        va="center", # va="center"
        fontsize=14,
        color=c154, # color="pink"
        bbox={
            "boxstyle": "round,pad=0.4",
            "facecolor": "white",
            "edgecolor": c154,
            "alpha": 0.95,
        },
        arrowprops={"arrowstyle": "->", "color": c154, "lw": 2},
        zorder=15,
    )



    #######################################################
    # frame8.162  plot the last 14 days
    # frame8_dots = 12 # 11 last 14 days dots. 8 warmest day , 9 november
    c802 = "#DD14C9CB"
    if frame8_dots > 10:
       ax.scatter(
        last_14_days["date"],
        last_14_days["temperature"],
        color=c802,    # color="red"
        marker="o",
        zorder=5,
        label="Temperature the last 14 days",
    )

    # frame8.164  upper legend  line2 and text for purple quadratic_fit
    if frame8_dots > 15:
       ax.plot(
        forecast_dates,
        forecast_quadratic_fit,
        color="purple",
        linestyle="--", # dashed
        linewidth=2.5,
        label=f"Quadratic fit3 since {x_frame8_min}",
    )
    # frame8.166  upper legend  line3 and text for green linear_fit
    if frame8_dots > 16:
       ax.plot(
        forecast_dates,
        forecast_linear_fit,
        color="#228B22",
        linestyle="--",
        linewidth=2.5,
        label=f"Linear fit1 since {x_frame8_min}",
    )

    # frame8.168  upper legend  line4 and text for orange linear_fit2
    if frame8_dots > 17:
      ax.plot(
        forecast_dates[forecast_fit2_mask],
        forecast_linear_fit2,
        color="orange",
        linestyle=":",
        linewidth=2.5,
        label=f"Linear fit2 last {frame5_days_linear_fit} days",
       )

    ########################################
    # frame8.170  purple quadratic_fit box1 text 0.1
    quadratic_formula = (
        #f"T = {quadratic_year_coefficients[0]:.5f} * year² "
        #f"{quadratic_year_coefficients[1]:+.1f} * year "
        #f"{quadratic_year_coefficients[2]:+.1f} °C\n"
        # f"Quadratic fit   R² = {quadratic_r_squared:.4f}"
        f"Quadratic fit3 uses all ERA5 data since {x_frame8_min}."
        f"\n"
        f"Quadratic fit3 breaches 2°C in the year {year_pass_2C_quadratic:.1f}"
    )
    # frame8.172   purple quadratic_fit box1 plot
    if frame8_dots > 18:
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
    # frame8.174  green linear_formula box2 text
    linear_formula = (
        #f"T = {linear_year_coefficients[0]:.4f} * year "
        #f"{linear_year_coefficients[1]:+.1f} °C     R² = {linear_r_squared:.4f}\n"
        f"Linear fit1 uses all ERA5 data since {x_frame8_min}."
        f"\n"
        f"Linear fit1 breaches 2°C in the year {year_pass_2C_linear:.1f}"
    )
    # frame8.175  green linear_formula box2 plot
    if frame8_dots > 19:
       ax.text(
        0.55, # x   0....1 right
        0.35 , # y   0....1 top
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
    # frame8.161  orange linear2_formula box3 text
    linear_fit2_formula = (
        f"Linear fit2 uses last {len(linear_fit2_data)} days => {temp_linear2_decade:.2f}°C /decade"
        f"\n"
        f"Linear fit2 breaches 2°C in the year {year_pass_2C_linear2:.1f}"
    )
    # frame8.164  orange linear2_formula box3 plot
    if frame8_dots > 20:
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
       

    ##########################################
    # frame8.180 texbox pointing to 2.3°C record 2026-11-28\nHighest Temperature Anomaly
    # frame8_dots = 9 # 11 last 14 days dots. 8 warmest day , 9 november
    if frame8_dots > 7:
      ax.annotate(
         "2.30°C is the daily record 2026-11-28",
        xy=(
            pd.Timestamp("2026-11-28"),
            2.299,
        ),
        xycoords="data",
        xytext=(
           0.4,   # x   0....1 right
           0.74,
        ),
        textcoords="axes fraction",
        ha="left",
        va="center",
        fontsize=12,
        color=c802,
        bbox={
        "boxstyle": "round,pad=0.4",
        "facecolor": "white",
        "edgecolor": c802,
        "alpha": 0.95,
         },
        arrowprops={
        "arrowstyle": "->",
        "color": c802,
        "lw": 1.5,
        "relpos": (1, 0.5),   # <-- right-middle edge of the bbox
        },
       zorder=15,
       )
   


   

    ##########################################
    # frame8.184 texbox pointing to 2026-12-01: 2.143 °C
    # frame8_dots = 9 # 11 last 14 days dots. 8 warmest day , 9 november
    if frame8_dots > 17:
       ax.annotate(
        "2026-12-01: 2.143 °C",
        xy=(
            pd.Timestamp("2026-12-01"),
            2.143,
        ),
        xycoords="data",
        xytext=(
            0.35,
            0.64),
        textcoords="axes fraction",
        ha="left",
        va="center",
        fontsize=12,
        color=c502,
        bbox={
            "boxstyle": "round,pad=0.4",
            "facecolor": "white",
            "edgecolor": c502,
            "alpha": 0.95,
        },
        arrowprops={
            "arrowstyle": "->",
            "color": "black",
            "lw": 1.5,
            "relpos": (1, 0.5),   # <-- arrow starts at right-middle of the box
        },
        zorder=15,
    )


    ##########################################
    # frame8.186 texbox pointing to 2026-11-27: 2.05 °C
    # frame8_dots = 9 # 11 last 14 days dots. 8 warmest day , 9 november
    if frame8_dots > 8:
       ax.annotate(
        "November 2026 is first month above 2.05°C",
        xy=(
            pd.Timestamp("2026-11-27"),
            2.05,
        ),
        xycoords="data",
        xytext=(
            0.4,
            0.67),
        textcoords="axes fraction",
        ha="left",
        va="center",
        fontsize=12,
        color=c802,
        bbox={
            "boxstyle": "round,pad=0.4",
            "facecolor": "white",
            "edgecolor": c802,
            "alpha": 0.95,
        },
        arrowprops={
            "arrowstyle": "->",
            "color": c802,
            "lw": 1.5,
            "relpos": (1, 0.5),   # <-- arrow starts at right-middle of the box
        },
        zorder=15,
    )


    ###############################################################
    # frame8.190 print the headline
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
    elif frame_id_all > 7:   # frame_id_all = 12 # write frame number on left upper corner
         ax.set_title(
            f"Frame8 - Hansen 1g.Seasonal mean Global Surface Temperature (ERA5 Base Period 1850 - 1900)",
            loc="left",
            x=-0.05,
            fontsize=18,
            pad=20,   # gap between title baseline and top of axes (points)
            )
    else:
         ax.set_title(
           f"Hansen 1g.Seasonal mean Global Surface Temperature (ERA5 Base Period 1850 - 1900)",
           loc="left",
           x=-0.05,
           fontsize=18,
           pad=20,   # gap between title baseline and top of axes (points)
          )


    # frame8.200 x axis
    ax.set_xlabel("Date")
    # frame8.160 y axis
    ax.set_ylabel("Temperature Anomaly (°C)")
    # frame8.170
    ax.set_xlim(x_frame8_start, x_frame8_end)
    # frame8.174 scale the y axis, as declared in config.py
    ax.set_ylim(y_808min, y_808max)

    # frame8.180 print legend inside the plot
    ax.yaxis.set_major_locator(MultipleLocator(0.5))
    ax.yaxis.set_minor_locator(MultipleLocator(0.1))
    date_locator = mdates.AutoDateLocator(minticks=4, maxticks=8)
    ax.xaxis.set_major_locator(date_locator)
    ax.xaxis.set_major_formatter(mdates.ConciseDateFormatter(date_locator))
    # frame8.200
    year_gridlines = pd.date_range(
        start=x_frame8_start,
        end=x_frame8_end,
        freq="YS",
    )
    five_year_gridlines = year_gridlines[year_gridlines.year % 5 == 0]
    annual_gridlines = year_gridlines[year_gridlines.year % 5 != 0]
    ax.vlines(
        annual_gridlines,
        0,
        1,
        transform=ax.get_xaxis_transform(),
        color="0.9",
        linewidth=0.35,
        zorder=0,
    )
    ax.vlines(
        five_year_gridlines,
        0,
        1,
        transform=ax.get_xaxis_transform(),
        color="0.65",
        linewidth=0.9,
        zorder=0,
    )
    # frame8.220
    ax.grid(True, which="major", axis="y", alpha=0.3)
    ax.grid(True, which="minor", axis="y", alpha=0.15)
    # frame8.225 temperature band 1.5 to 2.0 °C
    ax.axhspan(1.5, 2.0, color="#2196D19A", alpha=0.06, zorder=0)

    # frame8.230 print the legend (line 1 line 2 line 3)
    ax.legend(loc="upper left")

    ax.axhspan(1.5, 2.0, color="#2196D19A", alpha=0.06, zorder=0)


    # frame8.240   print in line 12 below the plot
    fig.text(
        0.08, # x value 0.5 is middle  0.4 center
        0.01,
        f"{latest_era5_date:%Y-%m-%d} "
        # f"  Temperature={latest_era5_temp}°C  10d={temp_last_10_days:.3f}°C   30d={temp_last_30_days:.3f}°C  90d={temp_last_90_days:.3f}°C  from ERA5 + {frame5_offset} ",
        f"  Temperature={latest_era5_temp:.3f}°C  Last 10days={temp_last_10_days:.3f}°C"
        f"  30d={temp_last_30_days:.3f}°C"
        f"  90d={temp_last_90_days:.3f}°C"
        f"  180d={temp_last_180_days:.3f}°C"
        f"  last year={temp_last_365_days:.3f}°C ",
        ha="left",   # ha="center",
        fontsize=12,
    )


    # frame8.240   print in line 14 below the plot
    # text_4_add_text(ax, tr2x, tr2y, text68, c68, trs) # from text.py


    # text_4_add_text(ax, tr2x, tr2y, text68, c68, trs) # from text.py

    # frame8.250  line 14 (f"-0.4 Source"
    text_below = (f"Source"
                  f" https://sites.ecmwf.int/data/climatepulse/data/series/"
                  f"era5_daily_series_2t_global.csv"
                  f"           last ERA5 entry: {latest_era5_date:%Y-%m-%d}"
                )
    # frame8.260  line 14    lry = -0.4     tr2y = -.26  tr4y = -.40
    lry = -0.21
    lrx = -0.06
    ax.text(lrx, lry , text_below, color="black", fontname="Arial", fontsize=12,
            transform=ax.transAxes)


    # frame8.250  text_1_print_line(ax)
    # frame8.260  text_1_print_line   lry = -0.34     tr2y = -.26  tr4y = -.40
    lry = -0.45
    lrx = -0.06
    # ax.text(lrx, lry , text_below, color="black", fontname="Arial", fontsize=12,
    #        transform=ax.transAxes)




    # frame8.350  text_1_print_line(ax)
    text_below = (f"    https://thomas1960.substack.com/ "
                  f"   "
                  f"     https://github.com/Boettcher1960/5_CO2_EEI_T"
                  f"                  frame8"
                  f" " )

    # frame8.360  text_1_print_line   lry = -0.34     tr2y = -.26  tr4y = -.40
    lry = -0.26
    ax.text(-0.08, lry , text_below, color="black", fontname="Arial", fontsize=12,
            transform=ax.transAxes)

    # frame8.270
    # left = 0	Left edge of subplot area at x = 0 (very left of figure)
    # bottom = 0.05	Subplots can't go below 5% from the bottom
    # right = 1	Right edge at x = 1 (very right of figure)
    # top = 0.95	Subplots can't go above 95% from the bottom (5% margin at top)
    # fig.tight_layout(rect=(0, 0.08, 1, 0.94))
    # fig.savefig(output_plot, dpi=300, bbox_inches="tight")
    # print("temp_1054 why no print? ")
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
           "Frame8 quadratic fit: "
           f"T = {quadratic_year_coefficients[0]:.9f} year^2 "
           f"{quadratic_year_coefficients[1]:+.9f} year "
           f"{quadratic_year_coefficients[2]:+.9f}; R² = {quadratic_r_squared:.6f}"
            )
    if print_debug > 10:
       print()
       print(f"Frame8 quadratic formula: {quadratic_formula.replace(chr(10), '; ')}")
       print(f"year_pass_1C7_quadratic: {year_pass_1C7_quadratic:.3f}")
       print(f"year_pass_2C_quadratic: {year_pass_2C_quadratic:.3f}")
       print(f"year_pass_2C5_quadratic: {year_pass_2C5_quadratic:.3f}")
       print()
    if print_debug > 9:
       print(f"Frame8 linear formula: {linear_formula.replace(chr(10), '; ')}")
       print(
          "Frame8 linear fit: "
           f"T = {linear_year_coefficients[0]:.9f} year "
           f"{linear_year_coefficients[1]:+.9f}; R² = {linear_r_squared:.6f}"
           )
       print(f"year_pass_2C_linear: {year_pass_2C_linear:.3f}")
    if print_debug > 9:
       print(
           f"Frame8 linear fit2 ({len(linear_fit2_data)} rows): "
           f"T = {linear_fit2_year_coefficients[0]:.9f} year "
           f"{linear_fit2_year_coefficients[1]:+.9f}; "
           f"R² = {linear_fit2_r_squared:.6f}"
           )
        # calculate the decadial temperature change
       print(f"temp_linear2_decade: {temp_linear2_decade:.3f} °C per decade")
       print(f"year_pass_2C_linear2: {year_pass_2C_linear2:.3f}")


    if frame_save > 2:
       if frame_save > 3:
           fig.savefig(
               save_root + "temp/frame8_era5_temperature.png",
               dpi=300,
               bbox_inches="tight",
           )
       if frame_save > 13:
           fig.savefig(
               "temp/frame8_era5_temperature.png",
               dpi=300,
               bbox_inches="tight",
           )
       if print_debug > 19:
           print(f"main_429: {frame_save} save frame8_era5_temperature.png")

    if frame_save > 4:
       output_csv = save_root + "temp/frame8_ERA5.csv"
       output_data.to_csv(output_csv, index=False, float_format="%.6f")
       if frame_save > 14:
           output_data.to_csv(
               "temp/frame8_ERA5.csv",
               index=False,
               float_format="%.6f",
           )
       
    plt.show()

    if print_debug > 5:
        filename = "figure_5_EEI"
        path2 = f"/Users/thomasboettcher/Desktop/{filename}"
        if frame_save > 3: # save figure_5_EEI.png to desktop
           fig.savefig(path2, dpi=300, bbox_inches="tight")
           if print_debug > 9:
              print(f"hansen_958: saved figure_5 to desktop {path2}")

    if print_debug > 5:
       print(f"hansen_962: end of frame8_era5_temperature.png")
       for season_name, season_year, mean_temperature in requested_season_values:
           print(f"{season_name}_{season_year}: {mean_temperature:.3f} °C")
       print(f"hansen_963: end of frame8_era5_temperature.png")

    plt.close(fig)
