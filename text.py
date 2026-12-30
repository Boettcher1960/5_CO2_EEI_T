# text_annotations.py
# version 5g25
# row 1  ,    print line 1 below the plot ,     text_1_print_line() ,              line  21
# row 0  ,    print line 0 above the plot ,     text_2_print_head_line() ,         line  40
# text_1_print_line(fig, ax1, filename, v, header_parameter, tr1y): line 15
# text_2_print_head_line(ax1, x_frame1_min, x_frame1_max, yl_mode): line 30
# text_3_add_legend_line(fig, x1, x2, y, color, linewidth=2, marker="o", markersize=5): line48
# text_9_print_7_lines line 117
# row 1  ,    print line 1 below the plot ,     text_1_print_line() ,              line  21
# row 4,      print line 4 below the plot ,     text_9_print_7_lines() ,           line 229
# row 6,      print line 6 below the plot ,     text_9_print_7_lines() ,           line 308    

import os
import sys
import pandas as pd
from matplotlib.lines import Line2D

# Import modules
from config import *
from data_processing import *
from plotting import *
from data_processing import *
from main import v


# text_3_add_legend_line(fig, x1, x2, y, color, linewidth=2, marker="o", markersize=5): line48
def text_3_add_legend_line(fig, x1, x2, y, color, linewidth=2, marker="o", markersize=4):
    """Add a legend line to the figure"""
    line = Line2D([x1-0.02, x2], [y+ 0.003, y+ 0.003], transform=fig.transFigure,
                  marker=marker, markersize=markersize, color=color, linewidth=linewidth)
    fig.add_artist(line)
    return line

def text_add_dotted_line(fig, x1, x2, y, color, linewidth=2, marker="o", markersize=3):
    # line = Line2D([x1, x2+0.02], [y, y], transform=fig.transFigure,
    #              marker=marker, markersize=markersize, color=color, linewidth=linewidth)
    line = Line2D(
           [x1 -0.02, x2 ], [y , y],
           transform=fig.transFigure,
           marker=marker,
           markersize=markersize,
           color=color,
           # linestyle="None", 
           linestyle=":",
           linewidth = 3                  )
    fig.add_artist(line)
    return line

def text_add_dashed_line(fig, x1, x2, y, color, linewidth=2, marker="o", markersize=3):
    # line = Line2D([x1, x2+0.02], [y, y], transform=fig.transFigure,
    #              marker=marker, markersize=markersize, color=color, linewidth=linewidth)
    line = Line2D(
           [x1-0.02, x2 + 0.01], [y , y ],
           transform=fig.transFigure,
           marker=marker,
           markersize=markersize,
           color=color,
           # linestyle="None", 
           linestyle="--",
           linewidth = 3                  )
    fig.add_artist(line)
    return line

def text_4_add_text(ax, x, y, text, color, fontsize=20):
    """Add a text row below the plot"""
    ax.text(x, y, text, color=color, fontname="Arial", fontsize=fontsize,
           transform=ax.transAxes)



# row 1  ,    print line 1 below the plot ,     text_1_print_line() ,              line  21
def text_1_print_line(fig, ax1, filename, v, header_parameter, tr1y):
    #text_below = (f"Figure from  "
    #              f"https://github.com/Boettcher1960/5_CO2_EEI_T      "
    #              f" {filename} version {v} ")
    #               https://thomas1960.substack.com/
    latest_era5_date_label = ""
    latest_era5_temperature_label = ""
    era5_csv = "temp/era5.csv"
    if os.path.exists(era5_csv):
        era5_data = pd.read_csv(
            era5_csv, usecols=["date", "ano_91-20"]
        )
        era5_data["date"] = pd.to_datetime(era5_data["date"], errors="coerce")
        era5_data["ano_91-20"] = pd.to_numeric(
            era5_data["ano_91-20"], errors="coerce"
        )
        era5_data = era5_data.dropna(subset=["date", "ano_91-20"])
        if not era5_data.empty:
            latest_era5_row = era5_data.sort_values("date").iloc[-1]
            latest_era5_date = latest_era5_row["date"]
            day_number = float(latest_era5_date.dayofyear)
            if latest_era5_date.is_leap_year:
                if latest_era5_date.month > 2:
                    day_number -= 1
                elif latest_era5_date.month == 2 and latest_era5_date.day == 29:
                    day_number -= 0.5
            latest_era5_temperature = (
                latest_era5_row["ano_91-20"]
                + daily_temperature_offset(day_number)
            )
            latest_era5_date_label = f"{latest_era5_date:%Y-%m-%d}"
            latest_era5_temperature_label = (
                f" temperature: {latest_era5_temperature:.3f}°C"
            )

    text1_frame1 = (f"{latest_era5_date_label}  "
                  f" {latest_era5_temperature:.3f}°C" 
                  f"    https://thomas1960.substack.com/ "
                  # f"        figure={frame1} "
                  f"    https://github.com/Boettcher1960/5_CO2_EEI_T/ "
                  f"  version={v}"
                  f"  ")
    if line4_play == 7:
        ax1.text(-0.1, tr1y, text1_frame1, color="black", fontname="Arial", fontsize=14, transform=ax1.transAxes)

    print(f"{latest_era5_date_label}  {latest_era5_temperature_label}")


# row 0  ,    print line 0 above the plot ,     text_2_print_head_line() ,         line  40
# text_2_print_head_line(ax1, x_frame1_min, x_frame1_max, yl_mode): line 30
def text_2_print_head_line(ax1, x_frame1_min, x_frame1_max, yl_mode):
    trs = 20
    if frame1 > 100:  
       ax1.text(-0.1, 1.05, text100, color="black", fontname="Arial", fontsize=trs, transform=ax1.transAxes)

    # "CO2 concentration in ppm   CO2= 0.0132t² - 51t + 49,536   (CO2 emission linear)  23", 
    elif plot23_Glen_CO2 == 2: # cumulative CO2 emissions in Gt     Carbon Brief / Our World in Data  
        header = f"CO2 concentration in ppm calculated   {x_frame1_min} to {x_frame1_max}."
        ax1.text(-0.1, 1.05, header, color="black", fontname="Arial", fontsize=trs,
                transform=ax1.transAxes)
    elif plot25_long_CO2 == 2: # cumulative CO2 emissions in Gt     Carbon Brief / Our World in Data  
        header = f"CO$_2$ concentration matches the absorbed long wave radiation    {x_frame1_min} to {x_frame1_max}."
        ax1.text(-0.1, 1.05, header, color="black", fontname="Arial", fontsize=trs,
                        transform=ax1.transAxes)
    elif plot31_CO2_emission == 2: # cumulative CO2 emissions in Gt     Carbon Brief / Our World in Data  
        header = f"cumulative CO2 emissions in GtCO2 from Carbon Brief {x_frame1_min} to {x_frame1_max}."
        ax1.text(-0.1, 1.05, header, color="black", fontname="Arial", fontsize=trs,
                transform=ax1.transAxes)
    elif plot32_CO2_emission == 2: # cumulative CO2 emissions in Gt     Carbon Brief / Our World in Data  
        header = f"! cumulative CO2 emissions in GtC. Carbon_Brief_2024=500GtC + 275GtC from AMOC = 780 GtC !!"
        ax1.text(-0.1, 1.05, header, color="black", fontname="Arial", fontsize=trs, transform=ax1.transAxes)
    elif plot42_EEI_48month == 2:
        header = f"Earth Energy Imbalance EEI warms the Earth     CERES Aug.2026     Plot {x_frame1_min} to {x_frame1_max}."
        ax1.text(-0.1, 1.05, header, color="black", fontname="Arial", fontsize=trs,  transform=ax1.transAxes)
    elif plot43_eei_12month == 2:
        header = f"Earth Energy Imbalance EEI=ASR-OLR  CERES-TOA Aug. 2026 Plot {x_frame1_min} to {x_frame1_max}."
        ax1.text(-0.1, 1.05, header, color="black", fontname="Arial", fontsize=trs,   transform=ax1.transAxes)
    elif plot45_OLR == 2:
        header = f"Outgoing Longwave Radiation OLR in   W/m²  Plot {x_frame1_min} to {x_frame1_max}."
        ax1.text(-0.1, 1.05, header, color=c45, fontname="Arial", fontsize=trs,
                transform=ax1.transAxes)
    # ax1.set_ylabel("NASA CERES Earth Energy: ASR = OLR + EEI in W/m²  ", color=c46, fontsize=20)
    elif plot46_ASR == 2:
        header = f"NASA CERES Earth Energy Imbalance: ASR and OLR in W/m² (Aug. 2026) Plot {x_frame1_min} to {x_frame1_max}."
        ax1.text(-0.1, 1.05, header, color="black", fontname="Arial", fontsize=trs,
                transform=ax1.transAxes)
    elif line2_play == 60   :
        header = f"Globale Warming  - - Temperature in °C  calculated from EEI - - years {x_frame1_min} to {x_frame1_max}."
        ax1.text(-0.1, 1.05, header, color="black", fontname="Arial", fontsize=trs,    transform=ax1.transAxes)
    elif line2_play == 61   :
        header = f"EEI Earth Energy Imbalance   CERES data from Oct. 2026    Plot {x_frame1_min} to {x_frame1_max}."
        ax1.text(-0.1, 1.05, header, color="black", fontname="Arial", fontsize=trs,     transform=ax1.transAxes)
    elif line2_play == 65   :
        header = f"EEI Earth Energy Imbalance   CERES data from Oct. 2026    Plot {x_frame1_min} to {x_frame1_max}."
        ax1.text(-0.1, 1.05, header, color="black", fontname="Arial", fontsize=trs,     transform=ax1.transAxes)

    elif line2_play == 67   :
            header = f"Earth’s albedo (reflectivity, in percent) CERES data from Aug. 2026    Plot {x_frame1_min} to {x_frame1_max}."
            ax1.text(-0.1, 1.05, header, color="black", fontname="Arial", fontsize=trs,    transform=ax1.transAxes)
    elif line2_play == 68   :
        header = f"Global Temperature Anomaly in °C  era5   Plot {x_frame1_min} to {x_frame1_max}"
        ax1.text(-0.1, 1.05, header, color="black", fontname="Arial", fontsize=trs, transform=ax1.transAxes)
    elif plot71_temperature == 2:
        header = f"Temperature in °C     71 quadratic calculation      year {x_frame1_min} to {x_frame1_max}"
        ax1.text(-0.1, 1.05, header, color="black", fontname="Arial", fontsize=trs, transform=ax1.transAxes)
    elif plot72_AESS_T == 2:
        header = f"Temperature in °C     72  plot72_AESS_T      year {x_frame1_min} to {x_frame1_max}"
        ax1.text(-0.1, 1.05, header, color="black", fontname="Arial", fontsize=trs, transform=ax1.transAxes)
    elif plot74_GIS_T == 2:
        # header = f"Global Surface Temperature GISS (74 Hansen +0.3°C ) years {x_frame1_min} to {x_frame1_max}."   
        header = f"Frame1  Global Surface Temperature in °C       year {x_frame1_min} to {x_frame1_max}."       
        ax1.text(-0.1, 1.05, header, color="black", fontname="Arial", fontsize=trs,   transform=ax1.transAxes)
    elif line2_play == 79:
        header = f"Frame1  era5 {era365_79}days  Global Surface Temperature in °C       year {x_frame1_min} to {x_frame1_max}."       
        ax1.text(-0.1, 1.05, header, color="black", fontname="Arial", fontsize=trs,   transform=ax1.transAxes)
    elif yl_mode == 4:
        header = f"Earth Energy Imbalance CERES_EBAF-TOA_Ed4.2.1 Aug. 2026 data. Plot {x_frame1_min} to {x_frame1_max}."
        ax1.text(-0.1, 1.05, header, color="black", fontname="Arial", fontsize=trs,   transform=ax1.transAxes)
    else:
        header = f"CO$_2$ measured at Mauna Loa {x_frame1_min} to {x_frame1_max}"
        ax1.text(-0.1, 1.05, header, color="black", fontname="Arial", fontsize=trs, transform=ax1.transAxes)




# 9.6 not called print line 6 below the plot explainations
def add_axis_info_line(ax, yl_mode, y_Emin, y_Emax, y_Tmin, y_Tmax, 
                       y_min, y_max, header_parameter, tr6y, c42):
    """Add line 6 with axis information"""
    trs = 20
    
    if yl_mode == 4:  # EEI mode
        # Left Y-axis info
        text6_left = f"Left Y axis: EEI = {y_Emin:.1f} ... {y_Emax:.1f} W/m²"
        ax.text(-0.12, tr5y, text6_left, color=c42, fontname="Arial", fontsize=trs,
                transform=ax.transAxes)
        
        # Right Y-axis info (Temperature)
        text6_right = f"Right Y axis: Temperature = {y_Tmin:.1f} ... {y_Tmax:.1f} °C"
        ax.text(0.42, tr5y, text6_right, color="red", fontname="Arial", fontsize=trs,
                transform=ax.transAxes)
    
    elif yl_mode == 2:  # CO2 mode
        text6_left = f"CO₂: {y_min} ... {y_max} ppm"
        ax.text(-0.12, tr6y, text6_left, color="blue", fontname="Arial", fontsize=trs,
                transform=ax.transAxes)
        
        text6_right = f"Temperature: {y_Tmin} ... {y_Tmax} °C"
        ax.text(0.42, tr6y, text6_right, color="red", fontname="Arial", fontsize=trs,
                transform=ax.transAxes)
    
    elif yl_mode == 7:  # Temperature mode
        text6_left = f"Temperature: {y_Tmin} ... {y_Tmax} °C"
        ax.text(-0.12, tr6y, text6_left, color="red", fontname="Arial", fontsize=trs,
                transform=ax.transAxes)
    else:
        text6_left = f"Left axis: EEI = {y_Emin:.1f} ... {y_Emax:.1f} W/m²"
        ax.text(-0.12, tr5y, text6_left, color=c42, fontname="Arial", fontsize=trs,
                transform=ax.transAxes)

    # Add parameter line (second line at bottom)
    text_params = f"Parameter code: {header_parameter}"
    ax.text(-0.12, tr6y - 0.07, text_params, color="black", fontname="Arial", fontsize=12,
            transform=ax.transAxes)
    # end 9.6 not called print line 6 below the plot explainations



# text_9_print_7_lines line 117
# 9.2 print line 2 blue Mauna Loa data below the figure
# 9.2.2 print line 22 below the plot explainations
# 9.3 print line 3 below the plot explainations
# 9.4 print line 4 below the plot explainations
# 9.5.2 print line 5 plot55_population_on marker="s"
def text_9_print_7_lines(fig, ax1, header_parameter):
    """Add all text annotations to the plot"""
    filename = os.path.basename(sys.argv[0])
    
    # Add header
    text_2_print_head_line(ax1, x_frame1_min, x_frame1_max, 8)
    
    # Add bottom text 
    if line4_play < 2: # line4_play == 1
       text_1_print_line(fig, ax1, filename, v, header_parameter, tr1y-0.3)
    else:
       text_1_print_line(fig, ax1, filename, v, header_parameter, tr1y) 
 

    # text_4_add_text(ax1, tr2x, tr5y, "--row5---main338--- tr5y", c43, trs)
    text_4_add_text(ax1, 0.9, tr7y, 
                    "-text184", 
                    "#EBEAD809", 10)

    # Add legend lines for active plots 
    # part 9.2 print line 2 below the plot main_350
    ########################## row 2 ################################
    if plot22_CO2_Mauna_Loa == 2: # 22.5.2 legend row 2
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr2y, c22)
        text_4_add_text(ax1, tr2x, tr2y, 
            "blue dots: CO$_2$ measured at Mauna Loa (2025 = 427.35 ppm)                                   22", 
                    c22, trs)
    elif plot23_Glen_CO2 == 2: # 23.5.4 legend row 4
       text_3_add_legend_line(fig, lr2x1, lr2x2, lr2y, c23)
       text_4_add_text(ax1, tr2x, tr2y, 
         "CO2 concentration in ppm   CO₂= 0.0132t² - 51t + 49,536   (CO2 emission linear)    23",   c23, trs)
    elif plot25_long_CO2 == 2: # 25.9
       text_3_add_legend_line(fig, lr2x1, lr2x2, lr2y, c23)
       text_4_add_text(ax1, tr2x, tr2y, 
         "green: CO$_2$ NOAA     800_000 year ice data                                                               25", 
         c25, trs)
    elif plot29_ETq == 2:    # 29.6
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, c29)
        text_4_add_text(ax1, tr2x, tr3y,  text29,   c29, trs)
    elif plot30_c == 2:    # 29.6
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, c30)
        text_4_add_text(ax1, tr2x, tr3y,  text30,   c30, trs)
    elif plot31_CO2_emission == 2: # 31.8
       print("text_094: plot31_CO2_emission = ", plot31_CO2_emission,  " 31.8 ") # 31.8
       text_3_add_legend_line(fig, lr2x1, lr2x2, lr2y, c31)
       text_4_add_text(ax1, tr2x, tr2y, 
         text31,   c31, trs)
    elif plot32_CO2_emission == 2: # 32.8
       print("text_202: plot32_CO2_emission = ", plot32_CO2_emission,  " 32.8 ") # 32.8
       text_3_add_legend_line(fig, lr2x1, lr2x2, lr2y, c31)
       text_4_add_text(ax1, tr2x, tr2y, 
         text32,  c32, trs)
    elif plot42_EEI_48month == 2:
       text_3_add_legend_line(fig, lr2x1, lr2x2, lr2y, c42)
       text_4_add_text(ax1, tr2x, tr2y, 
         "Earth Energy Imbalance [W/m²] moving average 48 month                                       42", 
         c42, trs)
    elif plot43_eei_12month == 2:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr2y, c43)
        text_4_add_text(ax1, tr2x, tr2y, 
                    "Earth Energy Imbalance [W/m²]                                    moving average 12 month    43", 
                    c43, trs)
    elif plot45_OLR == 2: # plot45_OLR = 4 # Outgoing Longwave Radiation OLR
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr2y, c45)
        text_4_add_text(ax1, tr2x, tr2y, text45 , c45, trs)
    elif plot46_ASR == 2: # line DataP423 df2['ASR'] = df2['sw_in'] - df2['sw_out']
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr2y, c46)
        text_4_add_text(ax1, tr2x, tr2y, 
                    "in ASR Absorbed Solar Radiation =input-output in [W/m²]moving average 48 month 46",  c46, trs)
    elif play_60_T_E > 0 and line2_play == 60: # EEI of 2 W/m² over 10 years results in 0.5°C warming
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr2y, c60)
        p60_text = f"Warming °C EEI of 2 W/m² applied 10 years warmes 0.5°C   m={play_60_T_E}  y={a60_start}  +{a60_offset}  60"
        text_4_add_text(ax1, tr2x, tr2y, p60_text, c60, trs)      
    elif play_61_EEI > 0 and line2_play == 61:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr2y, c61)
        p61_text = f"Earth Energy Imbalance [W/m2]  CERES 2026_08      moving average {play_61_EEI} month     61"
        text_4_add_text(ax1, tr2x, tr2y, p61_text, c61, trs) 
    elif play_65_ASR > 0 and line2_play == 65:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr2y, c65)
        p61_text = f"ASR Absorbed Solar Radiation     CERES 2026_10   moving average {play_65_ASR} month     65"
        text_4_add_text(ax1, tr2x, tr2y, p61_text, c65, trs)     
    elif play_67_albedo > 0 and line2_play == 67:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr2y, c67) 
        p67_text = f"Albedo = sw_out / sw_in             {play_67_albedo}-month moving average - min-max swapped      67"
        text_4_add_text(ax1, tr2x, tr2y, p67_text, c67, trs) 
    elif play68_ERA > 0 and line2_play == 68:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr2y, c68)
        p68_text = f"Temperature Anomaly in °C     era5-single-level      moving {play68_ERA} days average            68"
        text_4_add_text(ax1, tr2x, tr2y, p68_text, c68, trs)
    elif plot71_temperature == 2: # 71.5 legend
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr2y, c71)
        text_4_add_text(ax1, tr2x, tr2y, text71, c71, trs)
    elif plot72_AESS_T == 2: # 72.5 legend
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr2y, c72)
        text_4_add_text(ax1, tr2x, tr2y, text72, c72, trs)
    elif plot73_ECS_T == 2: # 72.5 legend
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr2y, c73)
        text_4_add_text(ax1, tr2x, tr2y, 
                    "Temperature in °C  temp73 = ECS * log2_value  73", 
                    c73, trs)
    elif plot74_GIS_T == 2: # 74.5 legend
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr2y, c74)
        text_4_add_text(ax1, tr2x, tr2y,  text74, c74, trs)
    elif plot76_my_T == 2: # 74.5 legend
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr2y, c76)
        text_4_add_text(ax1, tr2x, tr2y, 
                    "Temperature in °C   my guess                                                                      76", c76, trs)
    elif era365_79 > 0 and line2_play == 79:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr2y, c79)
        text_4_add_text(ax1, tr2x, tr2y, text79, c79, trs)

    ########################## row 3 ################################
    # print line 3 below the plot
    #if plot8_hansen_seasons == 3 and frame8_seasons in (1, 2, 4):
    if line3_play == 8:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, "black")
        # print legend row 4
        legend_title = (
            "Hansen Annual Temperature in °C"
            if frame8_seasons == 1
            else "Hansen Seasonal Temperature in °C"
        )
        text_4_add_text(
            ax1, tr2x, tr3y, legend_title, "black", trs
        )
        if frame8_seasons == 1:
            season_legend = ((0.60, "Jan-Dec", "black"),)
        elif frame8_seasons == 2:
            season_legend = (
                (0.60, "SON", "#c98949"),
                (0.72, "DJF", "blue"),
            )
        else:
            season_legend = (
                (0.51, "SON", "#c98949"),
                (0.62, "DJF", "blue"),
                (0.73, "MAM", "lightgreen"),
                (0.84, "JJA", "red"),
            )
        for marker_x, season_name, season_color in season_legend:
            ax1.scatter(
                marker_x,
                tr3y + 0.008,
                transform=ax1.transAxes,
                color=season_color,
                marker="s",
                s=49,
                edgecolors="black",
                clip_on=False,
                zorder=10,
            )
            text_4_add_text(
                ax1, marker_x + 0.012, tr3y, season_name, "black", trs
            )
        text_4_add_text(ax1, 0.95, tr3y, "8", "black", trs)


    elif plot22_CO2_Mauna_Loa == 3: # 22.5.3 legend row 3
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, c22)
        text_4_add_text(ax1, tr2x, tr3y, 
                    blue22_text, 
                    c22, trs)
    elif plot23_Glen_CO2 == 3: # 23.5.4 legend row 4
        # text23 = "CO2 calculated  dashed blue line = 0.0132251t² - 51.0337t + 49,536 ppm               23"
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, c23)
        text_4_add_text(ax1, tr2x, tr3y, 
                    text23, 
                    c23, trs)
    elif plot25_long_CO2 == 3: # 25.9
       text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, c25)
       text_4_add_text(ax1, tr2x, tr3y, 
         text25, c25, trs)
    elif plot29_ETq == 3:    # 29.6
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, c29)
        text_4_add_text(ax1, tr2x, tr3y,  text29,   c29, trs)
    elif plot30_c == 3:    # 29.6
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, c30)
        text_4_add_text(ax1, tr2x, tr3y,  text30,   c30, trs)
    elif plot31_CO2_emission == 3: # 31.8
       text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, c31)
       text_4_add_text(ax1, tr2x, tr3y, 
         text31, c31, trs)
    elif plot32_CO2_emission == 3: # 31.8
       text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, c32)
       text_4_add_text(ax1, tr2x, tr3y, 
         text32, c32, trs)
    elif plot42_EEI_48month == 3:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, c42)
        text_4_add_text(ax1, tr2x, tr3y, 
                    "Earth Energy Imbalance W/m² moving average 48 month                                         42", 
                    c42, trs)
    elif plot43_eei_12month == 3:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, c43)
        text_4_add_text(ax1, tr2x, tr3y, 
                    "Earth Energy Imbalance W/m² moving average 12 month                                         43", 
                    c43, trs)
    elif plot45_OLR == 3: # plot45_OLR = 4 # Outgoing Longwave Radiation OLR
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, c45)
        text_4_add_text(ax1, tr2x, tr3y, text45 , c45, trs)
    elif plot46_ASR == 3:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, c46)
        text_4_add_text(ax1, tr2x, tr3y, 
                    "Absorbed Solar Radiation ASR = OLR+EEI  W/m²       moving average 48 month    46", 
                    c46, trs)
    elif plank48 == 3:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, c48,3,"x",7)
        text_4_add_text(ax1, tr2x, tr3y, text48, c48, trs)
    elif plot49 == 3:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, c49,3,"o",7)
        text_4_add_text(ax1, tr2x, tr3y, text49, c49, trs)
    # part 5.2 plot52_delta_CO2_red_bars
    elif plot52_delta_CO2_red_bars == 3: # 52.4 row 3
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, c52)
        text_4_add_text(ax1, tr2x, tr3y, 
                    "CO2_delta_green_bars, the yearly CO2 Mauna Loa increase  (text224)                  52", c52, trs)    
    elif play_60_T_E > 0 and line3_play == 60: # EEI of 2 W/m² over 10 years results in 0.5°C warming
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, c60)
        p60_text = f"Warming °C EEI of 2 W/m² applied 10 years warmes 0.5°C   m={play_60_T_E}  y={a60_start}  +{a60_offset}  60"
        text_4_add_text(ax1, tr2x, tr3y, p60_text, c60, trs) 
    elif play_61_EEI > 0 and line3_play == 61:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, c61)
        p61_text = f"Earth Energy Imbalance [W/m2]  CERES 2026_08      moving average {play_61_EEI} month     61"
        text_4_add_text(ax1, tr2x, tr3y, p61_text, c61, trs) 
    elif play_62_EEA > 0 and line3_play == 62:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, c62)
        p62_text = f"EEA Earth Energy Accumulated in ZJ   = sum of EEI    moving average {play_62_EEA} month    62"
        text_4_add_text(ax1, tr2x, tr3y, p62_text, c62, trs) 
    elif play_63_CB == 5 and line3_play == 63:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, c63)
        text_4_add_text(ax1, tr2x, tr3y, text63, c63, trs) 
    elif play_64_ASR_anomaly > 0 and line3_play == 64:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, c64)
        p64_text = f"ASR absorbed solar radiation Anomaly in  [W/m²]       moving average {play_64_ASR_anomaly} month    64"
        text_4_add_text(ax1, tr2x, tr3y, p64_text, c64, trs) 
    elif play_65_ASR > 0 and line3_play == 65:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, c65)
        p65_text = f"ASR Absorbed Solar Radiation in [W/m²]                      moving average {play_65_ASR} month    65"
        text_4_add_text(ax1, tr2x, tr3y, p65_text, c65, trs) 
    elif play_66_OLR > 0 and line3_play == 66:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, c66)
        p66_text = f"OLR Outgoing Longwave Radiation in W/m²- All-Sky    moving average {play_66_OLR} month   66"
        text_4_add_text(ax1, tr2x, tr3y, p66_text, c66, trs) 
    elif play_67_albedo > 0 and line3_play == 67:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, c67)
        p67_text = f"Albedo = sw_out / sw_in             {play_67_albedo}-month moving average - min-max swapped      67"
        text_4_add_text(ax1, tr2x, tr3y, p67_text, c67, trs) 
    elif play68_ERA > 0 and line3_play == 68:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, c68)
        # p68_text = f"Temperature in °C climate.copernicus.eu/datasets/-era5-single-levels   {play68_ERA} days    68"
        p68_text = f"Temperature Anomaly in °C     era5-single-level      moving {play68_ERA} days average            68"
        text_4_add_text(ax1, tr2x, tr3y, p68_text, c68, trs)
    elif play69_AA > 0 and line3_play == 69:  # 69.85 write text in line 3 text.py line 347
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, c69)
        p64_text = f"AA    Albedo Anomaly in  [W/m²]     sw out / sw in          moving average {play69_AA} month    69"
        text_4_add_text(ax1, tr2x, tr3y, p64_text, c69, trs) 
    elif plot71_temperature == 3: # 71.5 legend    y = 0.0004x2 + 0.0019x + 0.5079
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, c71)
        text_4_add_text(ax1, tr2x, tr3y, text71, c71, trs)
    elif plot72_AESS_T == 3: # 72.5 legend
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, c72)
        text_4_add_text(ax1, tr2x, tr3y, text72, c72, trs)
    elif plot73_ECS_T == 3: # 73.5 legend
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, c73)
        text_4_add_text(ax1, tr2x, tr3y, text73, c73, trs)
    elif plot74_GIS_T == 3: # 74.6
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, c74)
        text_4_add_text(ax1, tr2x, tr3y, text74, c74, trs)
    elif linear_41_75 == 3: # 75.6
        text_add_dotted_line(fig, lr2x1, lr2x2, lr3y, c75)
        text_4_add_text(ax1, tr2x, tr3y, text75, c75, trs)
    elif plot76_my_T == 3: # 76.5.3 legend
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, c76)
        text_4_add_text(ax1, tr2x, tr3y, text76, c76, trs)
    elif plot_T_77 == 3: # 77.5.3 legend
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, c77)
        text_4_add_text(ax1, tr2x, tr3y, text77, c77, trs)
    elif plot_T_78 == 3: # 78.5.3 legend
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, c78)
        text_4_add_text(ax1, tr2x, tr3y, text78, c78, trs)
    elif era365_79 > 0 and line3_play == 79:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr3y, c79)
        p79_text = f"Temperature Anomaly in °C     era5-single-level      moving {era365_79} days average            79"
        text_4_add_text(ax1, tr2x, tr3y, p79_text, c79, trs)

    # row 4,      print line 4 below the plot ,     text_9_print_7_lines() ,           line 229
    ########################## row 4 ################################
    # print line 4 below the plot
    # print("text_342: plot34_CO2_emission = ", plot34_CO2_emission) # 34.8
    # if plot8_hansen_seasons == 4 and frame8_seasons in (1, 2, 4):
    if line4_play == 8:
        # print legend row 4
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr4y, "black")
        legend_title = (
            "Hansen Annual Temperature in °C"
            if frame8_seasons == 1
            else "Hansen Seasonal Temperature in °C"
        )
        text_4_add_text(
            ax1, tr2x, tr4y, legend_title, "black", trs
        )
        if frame8_seasons == 1:
            season_legend = ((0.60, "Jan-Dec", "black"),)
        elif frame8_seasons == 2:
            season_legend = (
                (0.60, "SON", "#c98949"),
                (0.72, "DJF", "blue"),
            )
        else:
            season_legend = (
                (0.51, "SON", "#c98949"),
                (0.62, "DJF", "blue"),
                (0.73, "MAM", "lightgreen"),
                (0.84, "JJA", "red"),
            )
        for marker_x, season_name, season_color in season_legend:
            ax1.scatter(
                marker_x,
                tr4y + 0.008,
                transform=ax1.transAxes,
                color=season_color,
                marker="s",
                s=49,
                edgecolors="black",
                clip_on=False,
                zorder=10,
            )
            text_4_add_text(
                ax1, marker_x + 0.012, tr4y, season_name, "black", trs
            )
        text_4_add_text(ax1, 0.95, tr4y, "8", "black", trs)
    elif plot22_CO2_Mauna_Loa == 4: # 22.5.4 legend row 4
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr4y, c22)
        text_4_add_text(ax1, tr2x, tr4y, 
                    blue22_text, 
                    c22, trs)
    elif plot23_Glen_CO2 == 4: # 23.5.4 legend row 4
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr4y, c23)
        text_4_add_text(ax1, tr2x, tr4y, 
                    text23, 
                    c23, trs)
    elif plot25_long_CO2 == 4: # 25.9.4
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr4y, c23)
        text_4_add_text(ax1, tr2x, tr4y,  text25,   c25, trs)
    elif plot28_E_T == 4:    # 28.9.4
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr4y, c28)
        text_4_add_text(ax1, tr2x, tr4y,  text28,   c28, trs)
    elif plot29_ETq == 4:    # 28.9.4
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr4y, c29)
        text_4_add_text(ax1, tr2x, tr4y,  text29,   c29, trs)
    elif plot30_c == 4:    # 29.6
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr4y, c30)
        text_4_add_text(ax1, tr2x, tr4y,  text30,   c30, trs)
    elif plot31_CO2_emission == 4: # 31.8
       text_3_add_legend_line(fig, lr2x1, lr2x2, lr4y, c31)
       text_4_add_text(ax1, tr2x, tr4y, 
         text31,  c31, trs)
    elif plot34_CO2_emission == 4: # 34.4
       print("text_344: plot34_CO2_emission  = ", plot34_CO2_emission, " mode ", plot34_CO2_emission_mode, " 34") # 34.9
       text_3_add_legend_line(fig, lr2x1, lr2x2, lr4y, c34)
       text_4_add_text(ax1, tr2x, tr4y, 
                text34,  c34, trs)
    elif plot42_EEI_48month == 4:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr4y, c42)
        text_4_add_text(ax1, tr2x, tr4y, 
                    "Earth Energy Imbalance EEI in W/m²                           moving average 48 month    42", 
                    c42, trs)
    elif plot43_eei_12month == 4:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr4y, c43)
        text_4_add_text(ax1, tr2x, tr4y, 
                    text43, c43, trs)
    elif plot45_OLR == 4: # plot45_OLR = 4 # Outgoing Longwave Radiation OLR
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr4y, c45)
        text_4_add_text(ax1, tr2x, tr4y, 
            "Outgoing Longwave Radiation OLR  W/m² moving average 48 month                          45", 
                    c45, trs)
    elif plot46_ASR == 4: # 
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr4y, c46)
        text_4_add_text(ax1, tr2x, tr4y, 
            "ASR Absorbed Solar Radiation ASR  W/m²                   moving average 48 month   46", 
                    c46, trs)
    elif plot47_albedo48 == 4: # plot47_albedo48 = 4 # 
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr4y, c47)
        text_4_add_text(ax1, tr2x, tr4y, 
            "Albedo = Shortwave_Flux / Incoming_Solar  in %        moving average 48 month    47", 
                    c47, trs)     
    elif plot49 == 4:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr4y, c49,3,"o",7)
        text_4_add_text(ax1, tr2x, tr4y, text49, c49, trs)
    # part 5.2 plot52_delta_CO2_red_bars
    elif plot52_delta_CO2_red_bars == 4: # 52.4 row 4
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr4y, c52)
        text_4_add_text(ax1, tr2x, tr4y, 
                    "plot52_delta_CO2_red_bars  (text259)  52", 
                    c52, trs)
    elif play_60_T_E > 0 and line4_play == 60: # EEI of 2 W/m² over 10 years results in 0.5°C warming
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr4y, c60)
        p60_text = f"Warming °C EEI of 2 W/m² applied 10 years warmes 0.5°C     m={play_60_T_E} y={a60_start} +{a60_offset}  60"
        if frame1 > 100: p60_text = text60
        text_4_add_text(ax1, tr2x, tr4y, p60_text, c60, trs) 
    elif play_61_EEI > 0 and line4_play == 61:
            text_3_add_legend_line(fig, lr2x1, lr2x2, lr4y, c61)
            p61_text = f"Earth Energy Imbalance [W/m2]  CERES 2026_08      moving average {play_61_EEI} month     61"
            text_4_add_text(ax1, tr2x, tr4y, p61_text, c61, trs) 
    elif play_62_EEA > 0 and line4_play == 62:
            text_3_add_legend_line(fig, lr2x1, lr2x2, lr4y, c62)
            p62_text = f"EEA Earth Energy Accumulated in ZJ   = sum of EEI     moving average {play_62_EEA} month   62"
            text_4_add_text(ax1, tr2x, tr4y, p62_text, c62, trs) 
    elif play_64_ASR_anomaly > 0 and line4_play == 64:
            text_3_add_legend_line(fig, lr2x1, lr2x2, lr4y, c64)
            p64_text = f"ASRA absorbed solar radiation Anomaly in  [W/m²]      moving average {play_64_ASR_anomaly} month    64"
            text_4_add_text(ax1, tr2x, tr4y, p64_text, c64, trs) 
    elif play_65_ASR > 0 and line4_play == 65:
            text_3_add_legend_line(fig, lr2x1, lr2x2, lr4y, c65)
            p65_text = f"ASR Absorbed Solar Radiation in [W/m²]                       moving average {play_65_ASR} month    65"
            text_4_add_text(ax1, tr2x, tr4y, p65_text, c65, trs) 
    elif play_66_OLR > 0 and line4_play == 66:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr4y, c66)
        # Outgoing Longwave Radiation OLR
        p66_text = f"OLR Outgoing Longwave Radiation in W/m²- All-Sky    moving average {play_66_OLR} month   66"
        text_4_add_text(ax1, tr2x, tr4y, p66_text, c66, trs) 
    elif play_67_albedo > 0 and line4_play == 67:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr4y, c67)
        p67_text = f"Albedo = sw_out / sw_in             {play_67_albedo}-month moving average - min-max swapped      67"
        text_4_add_text(ax1, tr2x, tr4y, p67_text, c67, trs) 
    elif play68_ERA > 0 and line4_play == 68:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr4y, c68)
        p68_text = f"Temperature in °C climate.copernicus.eu/datasets/-era5-single-levels   {play68_ERA} days    68"
        text_4_add_text(ax1, tr2x, tr4y, p68_text, c68, trs)
    elif play69_AA > 0 and line4_play == 69:  # 69.85 write text in line 3 text.py line 347
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr4y, c69)
        p69_text = f"AA    Albedo Anomaly in  [W/m²]     sw out / sw in          moving average {play69_AA} month    69"
        text_4_add_text(ax1, tr2x, tr4y, p69_text, c69, trs) 

    elif plot71_temperature == 4:  
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr4y, c71)
        text_4_add_text(ax1, tr2x, tr4y, text71, c71, trs)
    elif plot74_GIS_T == 4: # 74.6
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr4y, c74)
        text_4_add_text(ax1, tr2x, tr4y, text74 , c74, trs)
    elif linear_41_75 == 4: # 74.6
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr4y, c75)
        text_4_add_text(ax1, tr2x, tr4y, text75 , c75, trs)
    elif plot_T_77 == 4: # 77.5.3 legend
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr4y, c77)
        text_4_add_text(ax1, tr2x, tr4y, 
                    "Temperature in °C   quadratic           1950=0.2°C     2013=1°C     2023=1.5°C         77", c77, trs)
    elif plot_T_78 == 4: # 78.5.3 legend
        text_add_dashed_line(fig, lr2x1, lr2x2, lr4y, c78)
        text_4_add_text(ax1, tr2x, tr4y, text78, c78, trs)
    elif line4_play == 1: # only 2 curves in line 2 and line 3. line 4 is docu
        text_below = (# f" https://thomas1960.substack.com/ "
                  # f"   "
                  f"     https://github.com/Boettcher1960/5_CO2_EEI_T"
                  f"                  frame1"
                  f" " )
        text_4_add_text(ax1, tr2x - 0.17, tr4y, text_below, "black", trs)
    

    ########################## row 5 ################################
    if plot23_Glen_CO2 == 5: # 23.5.5 legend row 5
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr5y, c23)
        text_4_add_text(ax1, tr2x, tr5y, text23, c23, trs)
    elif plot25_long_CO2 == 5: # 25.9.4
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr5y, c23)
        text_4_add_text(ax1, tr2x, tr5y,  text25,   c25, trs)
    elif plot28_E_T == 5:    # 28.9.4
        text_add_dotted_line(fig, lr2x1, lr2x2, lr5y, c28)
        text_4_add_text(ax1, tr2x, tr5y,  text28,   c28, trs)
    elif plot29_ETq == 5:    # 28.9.4
        text_add_dashed_line(fig, lr2x1, lr2x2, lr5y, c29)
        text_4_add_text(ax1, tr2x, tr5y,  text29,   c29, trs)
    elif plot30_c == 5:    # 29.6
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr5y, c30)
        text_4_add_text(ax1, tr2x, tr5y,  text30,   c30, trs)
    elif plot42_EEI_48month == 5:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr5y, c42)
        text_4_add_text(ax1, tr2x, tr5y, 
                    "Earth Energy Imbalance W/m² moving average 48 month                                         42", 
                    c42, trs)
    elif plot43_eei_12month == 5:
            text_3_add_legend_line(fig, lr2x1, lr2x2, lr5y, c43)
            text_4_add_text(ax1, tr2x, tr5y, text43, c43, trs)
    elif part44_ceres_eei > 0:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr5y, c44)
        p44_text = f"Earth Energy Imbalance    W/m²   {part44_ceres_eei}-month moving average 44"
        text_4_add_text(ax1, tr2x, tr5y, p44_text, c44, trs) 
    elif plank48 == 5:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr5y, c48,3,"x",7)
        text_4_add_text(ax1, tr2x, tr5y, text48, c48, trs)
    elif plot55_population_on == 5: # 55.4 row 5 legende world data plot22_CO2_Mauna_Loa
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr5y, c55)
        text_4_add_text(ax1, tr2x, tr5y, text55, c55, trs) 
    elif a60_start > 2050:
        text_4_add_text(ax1, tr1x, tr5y,  text60a,   c60a, 15)
    elif play_61_EEI > 0 and line5_play == 61:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr5y, c61)
        p61_text = f"Earth Energy Imbalance [W/m2]  CERES 2026_08      moving average {play_61_EEI} month     61"
        text_4_add_text(ax1, tr2x, tr5y, p61_text, c61, trs) 
    elif play_62_EEA > 0 and line5_play == 62:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr5y, c62)
        p62_text = f"EEA Earth Energy Accumulated in ZJ   = sum of EEI     moving average {play_62_EEA} month   62"
        text_4_add_text(ax1, tr2x, tr5y, p62_text, c62, trs) 
    elif play_63_CB == 5 and line5_play == 63:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr5y, c63)
        text_4_add_text(ax1, tr2x, tr5y, text63, c63, trs) 
    elif play_65_ASR > 0 and line5_play == 65:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr5y, c65)
        p65_text = f"ASR Absorbed Solar Radiation in [W/m²]                      moving average {play_65_ASR} month    65"
        text_4_add_text(ax1, tr2x, tr5y, p65_text, c65, trs) 
    elif play_66_OLR > 0 and line5_play == 66:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr5y, c66)
        p66_text = f"OLR Outgoing Longwave Radiation in W/m²- All-Sky    moving average {play_66_OLR} month   66"
        text_4_add_text(ax1, tr2x, tr5y, p66_text, c66, trs) 
    elif play_67_albedo > 0 and line5_play == 67:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr5y, c67)
        p67_text = f"Albedo = sw_out / sw_in             {play_67_albedo}-month moving average - min-max swapped      67"
        text_4_add_text(ax1, tr2x, tr5y, p67_text, c67, trs) 
    elif play68_ERA > 0 and line5_play == 68:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr5y, c68)
        p68_text = f"Temperature in °C climate.copernicus.eu/datasets/-era5-single-levels {play68_ERA} days    68"
        text_4_add_text(ax1, tr2x, tr5y, p68_text, c68, trs)
    elif plot71_temperature == 5:  
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr5y, c71)
        text_4_add_text(ax1, tr2x, tr5y, text71, c71, trs)
    elif plot72_AESS_T == 5: # 72.5 legend
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr5y, c72)
        text_4_add_text(ax1, tr2x, tr5y, text72, c72, trs)
    elif plot73_ECS_T == 5: # 73.5 legend
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr5y, c73)
        text_4_add_text(ax1, tr2x, tr5y, text73, c73, trs)
    elif plot74_GIS_T == 5: # 74.6
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr5y, c74)
        text_4_add_text(ax1, tr2x, tr5y, 
                   "Temperature in °C giss.nasa.gov Hansen+0.3°C                                                       74", c74, trs)
    elif plot76_my_T == 5: # 76.5.3 legend
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr5y, c76)
        text_4_add_text(ax1, tr2x, tr5y, text76, c76, trs)
    elif plot_T_77 == 5: # 77.5.3 legend
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr5y, c77)
        text_4_add_text(ax1, tr2x, tr5y, 
                            "Temperature in °C   quadratic           1950=0.2°C     2013=1°C     2023=1.5°C         77", c77, trs)
    elif plot_T_78 == 5: # 78.5.3 legend
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr5y, c78)
        text_4_add_text(ax1, tr2x, tr5y, text78, c78, trs)
    elif era365_79 > 0 and line5_play == 79:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr5y, c79)
        text_4_add_text(ax1, tr2x, tr5y, text79, c79, trs)

    # end row 5 display 

    # row 6,      print line 6 below the plot ,     text_9_print_7_lines() ,           line 308
    ########################## row 6 ################################[W/m²]
    # in row 6 display play_61_EEI
    if play_61_EEI > 100 and line6_play == 61:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr6y, c61)
        p61_text = f"Earth Energy Imbalance [W/m²]  CERES 2026_08     moving average {play_61_EEI} month     61"
        text_4_add_text(ax1, tr2x, tr6y, p61_text, c61, trs) 
    elif plot29_ETq == 6:    # 28.9.4
        text_add_dashed_line(fig, lr2x1, lr2x2, lr6y, c29)
        text_4_add_text(ax1, tr2x, tr6y,  text29,   c29, trs)
    elif a60_start > 2050:
        text_4_add_text(ax1, tr1x, tr6y,  text60b,   c60a, 15)
    elif play_62_EEA > 0 and line6_play == 62:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr6y, c62)
        p62_text = f"EEA Earth Energy Accumulated in ZJ   = sum of EEI     moving average {play_62_EEA} month   62"
        text_4_add_text(ax1, tr2x, tr6y, p62_text, c62, trs) 
    elif play_64_ASR_anomaly > 0 and line6_play == 64:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr6y, c64)
        # Outgoing Longwave Radiation OLR
        p64_text = f"ASRA absorbed solar radiation Anomaly in  [W/m²]      moving average {play_64_ASR_anomaly} month    64"
        text_4_add_text(ax1, tr2x, tr6y, p64_text, c64, trs) 
    elif play_65_ASR > 0 and line6_play == 65:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr6y, c65)
        p65_text = f"ASR Absorbed Solar Radiation in [W/m²]                      moving average {play_65_ASR} month    65"
        text_4_add_text(ax1, tr2x, tr6y, p65_text, c65, trs) 
    elif play_66_OLR > 0 and line6_play == 66:
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr6y, c66)
        p66_text = f"OLR Outgoing Longwave Radiation in W/m²- All-Sky    moving average {play_66_OLR} month   66"
        text_4_add_text(ax1, tr2x, tr6y, p66_text, c66, trs) 
    
    elif plot74_GIS_T == 6: # 74.6
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr6y, c74)
        text_4_add_text(ax1, tr2x, tr6y, text74 , c74, trs)
        # end row 6 display 
    elif line6_play == 7:
        text1_frame1 = ( f"   https://thomas1960.substack.com/  https://github.com/Boettcher1960/5_CO2_EEI_T/  version={v}" )                     
        ax1.text(-0.1, tr6y, text1_frame1, color="black", fontname="Arial", fontsize=14, transform=ax1.transAxes)

   
    # row 7,      print line 6 below the plot ,     text_9_print_7_lines() ,           line 308
    ########################## row 6 ################################[W/m²]  
    if plot74_GIS_T == 7: # 74.6 tr7y = -.57
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr7y, c74)
        text_4_add_text(ax1, tr2x, tr7y, text74 , c74, trs)
    elif plot_T_78 == 7: # 78.5.3 legend
        text_3_add_legend_line(fig, lr2x1, lr2x2, lr7y, c78)
        text_4_add_text(ax1, tr2x, tr7y, text78, c78, trs)
    elif a60_start > 2050:
        text_4_add_text(ax1, tr1x, -.58,  text60c,   c60a, 15)
    elif line7_play < 7 : # row 7 line7_play = 99 # 99 no line 7 
        row7_text = f"Parameter {header_parameter}  Text826:"
        text_4_add_text(ax1, tr2x, tr7y, row7_text, "black", 16) 
    elif line7_play == 7:
        text1_frame1 = ( f"   https://thomas1960.substack.com/  https://github.com/Boettcher1960/5_CO2_EEI_T/  version={v}" )                     
        ax1.text(-0.1, tr7y, text1_frame1, color="black", fontname="Arial", fontsize=14, transform=ax1.transAxes)