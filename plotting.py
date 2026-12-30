# plotting.py
# version 5c99
# plot_1_axe ,  for: 22  plot22_CO2_Mauna_Loa = 2                             ,  line  121
# plot_6_remove_axe1(axes,yr6_delete):                                            line 365
# plot8_right_y_axe_for_ppm_22  plot22_CO2_Mauna_Loa                          ,  line  374
# plot8_right_y_axe_for_ppm_25       plot25_long_CO2                          ,  line  437
# plot8_right_y_axe_for_C_31 , plot31_CO2_emission , cumulative CO2 emissions ,  line  402
# plot8_right_y_axe_for_eei_42  plot42_EEI_48month   Earth Energy Imbalance   ,  line  450
# plot8_right_y_axe_for_eei_43  plot43_eei_12month   Earth Energy Imbalance   ,  line  460
# plot8_right_y_axe_for_OLR_45                                                ,  line  367
# plot8_right_y_axe_for_delta_ppm_increase_52      plot52_delta_CO2_red_bars  ,  line  397
# plot8_160_right_y_axe_55                         plot55_population_on       ,  line  412
# plot8_right_y_axe_for_C_62                                                  ,  line  520
# plot8_right_y_axe_for_T_71 ,  plot71_temperature                            ,  line  525
# plot8_right_y_axe_for_T_74 ,     plot74_GIS_T  ,   GISS Temperature         ,  line  501
# plot8_right_y_axe_for_T_75 ,     linear_41_75  ,   Hansen 0.41°C            ,  line  581
# plot8_right_y_axe_for_T_77 ,     plot_T_77    ,   my quadratic              ,  line  604
# plot_9_create_all_plots(ax1, data): line 400 600
# plot22_CO2_Mauna_Loa                                                                   line 530
# plot25_long_CO2,  NOAA 800_000 year ice data,      plot_9_create_all_plots() ,  line 447
# plot31_CO2_emission summed  co2_cumul.csv   Entity,Code,Year,Cumula           , line 603
# plot42_EEI_48month  Earth Energy Imbalance W/m² running average over 48 months   ok     line 748
# plot46_ASR  ASR=OLR+EEI AbsorbedSolar Radiation W/m² running average over 48 months line 793
# plot52_delta_CO2_red_bars,   Mauna Loa delta    ,  plot_9_create_all_plots() ,  line 630
# plot74_GIS_T,   GIS temperature add 0.3°C like Hansen    ,  plot_9_create_all_plots()   line 1040

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import MultipleLocator
from mpl_toolkits.axes_grid1 import make_axes_locatable
import matplotlib.pyplot as plt

# Import modules
from config import *
from data_processing import *
from models import *
from text import *
# from config import plot34_CO2_emission

if print_debug > 33:
   print("plotting: TOA", y_TOAmin, y_TOAmax, plot34_CO2_emission, play_61_EEI)



def setup_figure(scale_mode=10):
    """Setup the figure with appropriate size"""
    #if scale_mode == 7:
    #    fig, ax1 = plt.subplots(figsize=(13, 7))
    #elif scale_mode == 8:
    #    fig, ax1 = plt.subplots(figsize=(13, 8))
    #elif scale_mode == 10:
    fig, ax1 = plt.subplots(figsize=(13, 10))
    #else:
    #    fig, ax1 = plt.subplots(figsize=(13, 7))
    
    fig.subplots_adjust(bottom=0.30)
    return fig, ax1



def configure_right_y_axis(ax, y_Tmin, y_Tmax, color, label):
    """Configure a right y-axis for temperature"""

    ax.tick_params(axis="y", labelcolor=color, labelsize=20)
    ax.set_ylim(y_Tmin, y_Tmax)
    ax.yaxis.set_major_locator(MultipleLocator(0.5))
    ax.yaxis.set_minor_locator(MultipleLocator(0.1))
    ax.set_ylabel(label, color=color, fontsize=20, labelpad=10)
    print("plot_ 50: right axis ",label, "-")
    return ax
    # end 

def add_grid_lines(ax1): # called from main(271)
    # mayor grid lines vertical lines inside the plot to better read the y value
    for line in ax1.get_ygridlines():
        # line.set_color('green')  # major lines
        line.set_color('blue')
        line.set_alpha(0.5)
        line.set_linestyle('-')
        line.set_linewidth(1.1)
    
    ax1.grid(True, which="minor", axis="y", color="lightblue", alpha=0.94)

#def add_temperature_band(ax48, y_min=1.5, y_max=1.8):
#    ax48.axhspan(y_min, y_max, color="#B3D9FF", alpha=0.5, zorder=0)
def add_temperature_band(ax, y_min=1.5, y_max=2.0):
    """Add temperature band to the plot (for temperature axes only)"""
    # Only add if this is a temperature axis (not EEI axis)
    if hasattr(ax, 'get_ylabel'):
        ylabel = ax.get_ylabel()
        if 'Temperature' in ylabel or '°C' in ylabel:
            ax.axhspan(y_min, y_max, color="#2196D19A", alpha=0.06, zorder=0)

def add_vertical_bands(ax1, C280):
    """Add vertical bands for CO2 levels"""
    ax1.axhspan(4 * C280 - 2, 4 * C280 + 2, color="#4554A8C6", alpha=0.25, zorder=0)
    ax1.axhspan(2 * C280 - 2, 2 * C280 + 2, color="#4554A8C6", alpha=0.3, zorder=0)

def add_year_band(ax1, year_start=2025, year_end=2027):
    """Add vertical band for current year"""
    ax1.axvspan(year_start, year_end, color="#B3D9FF", alpha=0.5, zorder=0)


# plot_1_axe ,  for: 22  plot22_CO2_Mauna_Loa = 2                             ,  line  105
def plot_1_axe(ax1):
    """Configure the axes based on selected mode"""
    plt.xlim(x_frame1_min, x_frame1_max)
    ax1.grid(True)

    if plot22_CO2_Mauna_Loa == 2:  # 22.5 y axe left 
        ax1.set_ylim(y_22min, y_22max)
        ax1.set_ylabel("Mauna Loa CO₂ in ppm  ", color=c22, fontsize=20)
        ax1.tick_params(axis="y", labelcolor=c22, labelsize=20)
        y_mayor_ticks = 50 if (y_max - y_min) > 200 else 20
        y_minor_ticks = 10
        ax1.yaxis.set_major_locator(MultipleLocator(y_mayor_ticks))
        ax1.yaxis.set_minor_locator(MultipleLocator(y_minor_ticks))
    elif plot23_Glen_CO2 == 2:  # 23.5 y axe left 
        ax1.spines.left.set_position(("outward", 0))
        ax1.set_ylim(y_min, y_max)
        ax1.set_ylabel(" CO₂ in ppm  (atmosphere) ", color=c22, fontsize=20)
        ax1.tick_params(axis="y", labelcolor=c23, labelsize=20)
        y_mayor_ticks = 50 if (y_max - y_min) > 200 else 20
        y_minor_ticks = 10
        ax1.yaxis.set_major_locator(MultipleLocator(y_mayor_ticks))
        ax1.yaxis.set_minor_locator(MultipleLocator(y_minor_ticks))
    elif plot25_long_CO2 == 2:  # 23.5 y axe left 
        # ax42.spines.right.set_position(("outward", outward_right))
        ax1.spines.left.set_position(("outward", 0))
        ax1.set_ylim(y_25min, y_25max)
        ax1.set_ylabel(" CO₂ in ppm  (plot149) ", color=c25, fontsize=20)
        ax1.tick_params(axis="y", labelcolor=c25, labelsize=20)
        y_mayor_ticks = 5
        if (y_25max - y_25min) > 200:
            y_mayor_ticks = 50
            y_minor_ticks = 10
        elif (y_25max - y_25min) < 80:
            y_mayor_ticks = 10
            y_minor_ticks = 2
        elif (y_25max - y_25min) < 150:
            y_mayor_ticks = 20
            y_minor_ticks = 5
        else:
            y_mayor_ticks = 5
            y_minor_ticks = 1
        ax1.yaxis.set_major_locator(MultipleLocator(y_mayor_ticks))
        ax1.yaxis.set_minor_locator(MultipleLocator(y_minor_ticks))
    elif plot31_CO2_emission == 2:  # 31.5 y axe left 
        # ax42.spines.right.set_position(("outward", outward_right))
        ax1.spines.left.set_position(("outward", 0))
        ax1.set_ylim(y_31Gmin, y_31Gmax)
        ax1.set_ylabel("cumulative CO₂ emission in GtCO₂ ", color=c31, fontsize=20)
        ax1.tick_params(axis="y", labelcolor=c31, labelsize=20)
        y_mayor_ticks = 500 
        y_minor_ticks = 100
        ax1.yaxis.set_major_locator(MultipleLocator(y_mayor_ticks))
        ax1.yaxis.set_minor_locator(MultipleLocator(y_minor_ticks))
    elif plot32_CO2_emission == 2:  # 32.5 y axe left 
        # ax42.spines.right.set_position(("outward", outward_right))
        ax1.spines.left.set_position(("outward", 0))
        ax1.set_ylim(y_32min, y_32max)
        ax1.set_ylabel("cumulative CO₂ emissions in GtC    ", color=c32, fontsize=20)
        ax1.tick_params(axis="y", labelcolor=c32, labelsize=20)
        y_mayor_ticks = 100 
        y_minor_ticks = 50
        ax1.yaxis.set_major_locator(MultipleLocator(y_mayor_ticks))
        ax1.yaxis.set_minor_locator(MultipleLocator(y_minor_ticks))
    elif plot42_EEI_48month == 2:  # 43.5 y axe left 
        # ax42.spines.right.set_position(("outward", outward_right))
        ax1.spines.left.set_position(("outward", 0))
        ax1.set_ylim(y_42min, y_42max)
        ax1.set_ylabel("Earth Energy Imbalance EEI in W/m² ", color=c42, fontsize=20)
        ax1.tick_params(axis="y", labelcolor=c42, labelsize=20)
        y_mayor_ticks = 0.500 
        y_minor_ticks = 0.100
        if (y_42max - y_42min) > 5:
           y_mayor_ticks = 5
           y_minor_ticks = 1
        ax1.yaxis.set_major_locator(MultipleLocator(y_mayor_ticks))
        ax1.yaxis.set_minor_locator(MultipleLocator(y_minor_ticks))

    elif plot43_eei_12month == 2:  # 43.5 y axe left 
        ax1.spines.left.set_position(("outward", 1))
        ax1.set_ylim(y_43min, y_43max)
        ax1.set_ylabel("EEI Earth Energy Imbalance   [W/m²] ", color=c43, fontsize=20)
        ax1.tick_params(axis="y", labelcolor=c43, labelsize=20)
        y_mayor_ticks = 0.500 
        y_minor_ticks = 0.100
        ax1.yaxis.set_major_locator(MultipleLocator(y_mayor_ticks))
        ax1.yaxis.set_minor_locator(MultipleLocator(y_minor_ticks))
    elif plot45_OLR  == 2:  # 43.5 y axe left 
        ax1.spines.left.set_position(("outward", 0))
        ax1.set_ylim(y_45min, y_45max)
        ax1.set_ylabel("OLR Outgoing Longwave Radiation W/m² ", color=c45, fontsize=20)
        ax1.tick_params(axis="y", labelcolor=c45, labelsize=20)
        y_mayor_ticks = 0.5
        y_minor_ticks = 0.1
        ax1.yaxis.set_major_locator(MultipleLocator(y_mayor_ticks))
        ax1.yaxis.set_minor_locator(MultipleLocator(y_minor_ticks))
    elif plot46_ASR  == 2:  # 43.5 y axe left 
        ax1.spines.left.set_position(("outward", 0))
        ax1.set_ylim(y_46min, y_46max)
        ax1.set_ylabel("ASR absorbed solar radiation in W/m² ", color=c46, fontsize=20)
        ax1.tick_params(axis="y", labelcolor=c46, labelsize=20)
        y_mayor_ticks = 0.500 
        y_minor_ticks = 0.100
        ax1.yaxis.set_major_locator(MultipleLocator(y_mayor_ticks))
        ax1.yaxis.set_minor_locator(MultipleLocator(y_minor_ticks))
    elif line2_play == 60:  # play_60_T_E
        ax1.spines.left.set_position(("outward", 0))
        ax1.set_ylim(y_60min, y_60max)
        ax1.set_ylabel("Temperature in °C - calculated with EEI ", color=c60, fontsize=20)
        ax1.tick_params(axis="y", labelcolor=c60, labelsize=20)
        ax1.xaxis.set_major_locator(MultipleLocator(5))
        ax1.grid(True, axis="x", which="major", linewidth=1.5)
        ax1.xaxis.set_minor_locator(MultipleLocator(1))
        ax1.grid(True, axis="x", which="minor")
        y_mayor_ticks = 0.100
        y_minor_ticks = 0.02
        ax1.yaxis.set_major_locator(MultipleLocator(y_mayor_ticks))
        ax1.yaxis.set_minor_locator(MultipleLocator(y_minor_ticks))
    elif line2_play == 61:  # play_61_EEI = 36
        ax1.spines.left.set_position(("outward", 0))
        ax1.set_ylim(y_61min, y_61max)
        ax1.set_ylabel("EEI Earth Energy Imbalance   [W/m²] ", color=c61, fontsize=20)
        ax1.tick_params(axis="y", labelcolor=c61, labelsize=20)
        y_mayor_ticks = 0.500 
        y_minor_ticks = 0.100
        ax1.yaxis.set_major_locator(MultipleLocator(y_mayor_ticks))
        ax1.yaxis.set_minor_locator(MultipleLocator(y_minor_ticks))
    elif line2_play == 65:  # play_65_ASR = 48
        ax1.spines.left.set_position(("outward", 0))
        ax1.set_ylim(y_65min, y_65max)
        ax1.set_ylabel("EEI Earth Energy Imbalance   [W/m²] ", color=c61, fontsize=20)
        ax1.tick_params(axis="y", labelcolor=c61, labelsize=20)
        if y_65min < 238:
           y_mayor_ticks = 5
           y_minor_ticks = 1
        else:
           y_mayor_ticks = 0.500 
           y_minor_ticks = 0.100
        ax1.yaxis.set_major_locator(MultipleLocator(y_mayor_ticks))
        ax1.yaxis.set_minor_locator(MultipleLocator(y_minor_ticks))


    elif line2_play == 67:  # play_67_albedo = 12
        ax1.spines.left.set_position(("outward", 0))
        ax1.set_ylim(y_67min, y_67max)
        ax1.set_ylabel("Earth’s albedo (reflectivity, in percent)  ", color=c67, fontsize=20)
        ax1.tick_params(axis="y", labelcolor=c67, labelsize=20)
        y_mayor_ticks = 0.001
        y_minor_ticks = 0.0002
        ax1.yaxis.set_major_locator(MultipleLocator(y_mayor_ticks))
        ax1.yaxis.set_minor_locator(MultipleLocator(y_minor_ticks))
    elif line2_play == 68:
         ax1.spines.left.set_position(("outward", 0))
         ax1.set_ylim(y_68min, y_68max)
         ax1.set_ylabel("Temperature Anomaly from ERA5  in °C", color=c68, fontsize=20)
         ax1.tick_params(axis="y", labelcolor=c68, labelsize=20)
         y_mayor_ticks = 0.500 # 0.200 
         y_minor_ticks = 0.10 # 0.050
         ax1.yaxis.set_major_locator(MultipleLocator(y_mayor_ticks))
         ax1.yaxis.set_minor_locator(MultipleLocator(y_minor_ticks))
    elif plot71_temperature == 2:  # 71.5 y axe left  red quadratic Temperature = 0.000618t² - 2.459 t + 2446.0579 in °C 71
        # ax42.spines.right.set_position(("outward", outward_right))
        ax1.spines.left.set_position(("outward", 0))
        ax1.set_ylim(y_71min, y_71max)
        ax1.set_ylabel("Temperature in °C      71", color=c71, fontsize=20)
        ax1.tick_params(axis="y", labelcolor=c71, labelsize=20)
        y_mayor_ticks = 0.500 
        y_minor_ticks = 0.100
        ax1.yaxis.set_major_locator(MultipleLocator(y_mayor_ticks))
        ax1.yaxis.set_minor_locator(MultipleLocator(y_minor_ticks))
    elif plot72_AESS_T == 2:  # 72.5 y axe left  red quadratic Temperature = 0.000618t² - 2.459 t + 2446.0579 in °C 71
        # ax42.spines.right.set_position(("outward", outward_right))
        # ax1.spines.left.set_position(("outward", 3))
        ax1.spines.left.set_position(("outward", 0))
        ax1.set_ylim(y_72min, y_72max)
        ax1.set_ylabel(" Temperature in °C      72  AESS  ", color=c72, fontsize=20)
        ax1.tick_params(axis="y", labelcolor=c72, labelsize=20)
        y_mayor_ticks = 1
        y_minor_ticks = 0.200
        ax1.yaxis.set_major_locator(MultipleLocator(y_mayor_ticks))
        ax1.yaxis.set_minor_locator(MultipleLocator(y_minor_ticks))
    elif plot73_ECS_T == 2:  # 73.5 y axe left  red 
        # a
        ax1.spines.left.set_position(("outward", 3))
        ax1.set_ylim(y_Tmin, y_Tmax)
        ax1.set_ylabel(" Temperature in °C      73  (plot200)  ", color=c73, fontsize=20)
        ax1.tick_params(axis="y", labelcolor=c73, labelsize=20)
        y_mayor_ticks = 1 
        y_minor_ticks = 0.5
        ax1.yaxis.set_major_locator(MultipleLocator(y_mayor_ticks))
        ax1.yaxis.set_minor_locator(MultipleLocator(y_minor_ticks))
    elif plot74_GIS_T == 2:  # 74.5 y axe left  red 
        # a Temperature in °C giss.nasa.gov Hansen+0.3°C 74 
        ax1.spines.left.set_position(("outward", 0))
        ax1.set_ylim(y_74min, y_74max)
        ax1.set_ylabel("Temperature in °C", color=c74, fontsize=20)
        ax1.tick_params(axis="y", labelcolor=c74, labelsize=20)
        if y_74max < 2:
           y_mayor_ticks = 0.2 
           y_minor_ticks = 0.05
        else:
           y_mayor_ticks = 0.5 
           y_minor_ticks = 0.1
        ax1.yaxis.set_major_locator(MultipleLocator(y_mayor_ticks))
        ax1.yaxis.set_minor_locator(MultipleLocator(y_minor_ticks))
    elif plot76_my_T == 2:  # 76.5 y axe left  red 
        # my76_text="guessed quadratic temperature  my_T   76 "
        ax1.spines.left.set_position(("outward", 3))
        ax1.set_ylim(y_Tmin, y_Tmax)
        ax1.set_ylabel(" Temperature in °C  myguess  76  ", color=c76, fontsize=20)
        ax1.tick_params(axis="y", labelcolor=c76, labelsize=20)
        y_mayor_ticks = 0.5 
        y_minor_ticks = 0.1
        ax1.yaxis.set_major_locator(MultipleLocator(y_mayor_ticks))
        ax1.yaxis.set_minor_locator(MultipleLocator(y_minor_ticks))
    elif line2_play == 79:
        ax1.spines.left.set_position(("outward", 0))
        ax1.set_ylim(y_79min, y_79max)
        ax1.set_ylabel("Temperature from ERA5    [°C] ", color=c79, fontsize=20)
        ax1.tick_params(axis="y", labelcolor=c79, labelsize=20)
        y_mayor_ticks = 0.500 # 0.200 
        y_minor_ticks = 0.10 # 0.050
        ax1.yaxis.set_major_locator(MultipleLocator(y_mayor_ticks))
        ax1.yaxis.set_minor_locator(MultipleLocator(y_minor_ticks))
    else:    
        ax1.set_ylim(y_min, y_max)
        ax1.set_ylabel(" else generic y axe CO₂ in ppm  (plot146) ", color=c22, fontsize=20)
        ax1.tick_params(axis="y", labelcolor=c23, labelsize=20)
        y_mayor_ticks = 50 if (y_max - y_min) > 200 else 20
        y_minor_ticks = 10
        ax1.yaxis.set_major_locator(MultipleLocator(y_mayor_ticks))
        ax1.yaxis.set_minor_locator(MultipleLocator(y_minor_ticks))
    return ax1 
    # end plot_1_axe




# plot_6_remove_axe1(axes,yr6_delete): line 365
def plot_6_remove_axe1(axes,yr6_delete):
    for i, ax in enumerate(plt.gcf().get_axes()):
        ylabel = ax.get_ylabel()
        if print_debug > 19:
           print(f"plot_325: Axis {i}: yaxis side = {ax.yaxis.get_ticks_position()}, label = '{ylabel}'")
    if yr6_delete == 9:
       print("plot_327: no right y axes in figure")
       for i in range(1, len(axes)): # remove Axis 3, 4
           axes[i].yaxis.set_ticks([])  # Remove tick numbers
           axes[i].set_yticklabels([])  # Remove tick labels
           axes[i].spines['right'].set_visible(False)
           axes[i].set_ylabel('') # Remove any label
        # return
    elif yr6_delete == 1:
       i = yr6_delete
       print("plot_407: remove ", i, len(axes))
       axes[i].yaxis.set_ticks([])  # Remove tick numbers
       axes[i].set_yticklabels([])  # Remove tick labels
       axes[i].spines['right'].set_visible(False)
       axes[i].set_ylabel('') # Remove any label
    elif yr6_delete == 2:
       i = yr6_delete
       print("plot_415: remove ", i, len(axes))
       axes[i].yaxis.set_ticks([])  # Remove tick numbers
       axes[i].set_yticklabels([])  # Remove tick labels
       axes[i].spines['right'].set_visible(False)
       axes[i].set_ylabel('') # Remove any label
    elif yr6_delete == -1:
       if print_debug > 19:
          print("plot_349: no x axe removed ", i, len(axes)) 

# plot8_right_y_axe_for_ppm_22  plot22_CO2_Mauna_Loa                         ,   line  415
def plot8_right_y_axe_for_ppm_22(ax22,right22): # 22.4 line 375
    if print_debug > 9:
          print(f"plot_452: plot8_right_y_axe_for_ppm_22  22.3 ={plot22_CO2_Mauna_Loa} parameter 2 {right22}")
    if right22 > 0:
        outward_right = right22
    else:
        outward_right =  ( plot22_CO2_Mauna_Loa * yr_60 ) - yr_150
    if print_debug > 9:
          print(f"plot_431: plot8_right_y_axe_for_ppm_22  22.3 ={plot22_CO2_Mauna_Loa} parameter 2 {outward_right}")
    ax22.spines.right.set_position(("outward", outward_right))
    ax22.set_ylabel("CO2_Mauna_Loa in ppm             plot434                  22", color=c22, fontname="Arial",fontsize=16)
    ax22.tick_params(axis="y", labelcolor=c22)
    ax22.set_ylim(y_min, y_max) #8

def plot8_right_y_axe_for_ppm_23(ax23,right23): # 
    if print_debug > 9:
          print(f"plot_314:     plot23_Glen_CO₂ ={plot23_Glen_CO2} parameter 2 {right23}")
    if right23 > 0:
        outward_right = right23
    else:
        outward_right =  ( plot23_Glen_CO2 * yr_60 ) - yr_150
    ax23.spines.right.set_position(("outward", outward_right))
    ax23.set_ylabel("CO2 calculated:  t²-t  plot23_Glen", color=c23, fontname="Arial",fontsize=16)
    ax23.tick_params(axis="y", labelcolor=c23)
    ax23.set_ylim(y_min, y_max) #8

# plot8_right_y_axe_for_ppm_25       plot25_long_CO2                 ,   line  437
def plot8_right_y_axe_for_ppm_25(ax25,right22): # 22.4 line 375
    if print_debug > 9:
          print(f"plot_439: plot8_right_y_axe_for_ppm_25  25.3 ={plot25_long_CO2} parameter 2 {right22}")
    if right22 > 0:
        outward_right = right22
    else:
        outward_right =  ( plot25_long_CO2 * yr_60 ) - yr_150
    if print_debug > 9:
          print(f"plot_445: plot8_right_y_plot25_long_CO2  22.3 ={plot25_long_CO2} parameter 2 {outward_right}")
    ax25.spines.right.set_position(("outward", outward_right))
    #ax25.set_ylabel("CO₂ in ppm atmosphere      25", color=c25, fontname="Arial",fontsize=16)
    ax25.set_ylabel("CO$_2$ in ppm atmosphere      25", color=c25, fontname="Arial",fontsize=16)
    ax25.tick_params(axis="y", labelcolor=c25)
    ax25.set_ylim(y_25min, y_25max) #8

#  plot28_E_T 
def plot8_right_y_axe_for_C_28(ax28,right28): # 28.5
    if plot28_E_T == 3:
        outward_right =  ( 2.5 *  60 ) - yr_150
    elif plot28_E_T  == 4:
        outward_right =  ( 3.5 *  60 ) - yr_150
    else:
        outward_right =  ( 4.5 *  60 ) - yr_150
    ax28.spines.right.set_position(("outward", outward_right))
    ax28.set_ylabel("Temperature °C calculated EEI linear  28", color=c28, fontname="Arial",fontsize=18)
    ax28.tick_params(axis="y", labelcolor=c28)
    ax28.set_ylim(y_28min, y_28max) #

def plot8_right_y_axe_for_C_29(ax29,right29): # 29.5
    if plot29_ETq == 3:
        outward_right =  ( 2.5 *  60 ) - yr_150
    elif plot29_ETq  == 4:
        outward_right =  ( 3.5 *  60 ) - yr_150
    elif plot29_ETq  == 6:
        outward_right =  ( 5.5 *  60 ) - yr_150
    else:
        outward_right =  ( 4.5 *  60 ) - yr_150
    ax29.spines.right.set_position(("outward", outward_right))
    ax29.set_ylabel("Temperature °C from EEI quadratic  29", color=c29, fontname="Arial",fontsize=18)
    ax29.tick_params(axis="y", labelcolor=c29)
    ax29.set_ylim(y_29min, y_29max) #

def plot8_right_y_axe_for_C_30(ax30,right30): # 30.5
    if plot30_c == 3:
        outward_right =  ( 2.5 *  60 ) - yr_150
    elif plot30_c  == 4:
        outward_right =  ( 3.5 *  60 ) - yr_150
    else:
        outward_right =  ( 4.5 *  60 ) - yr_150
    ax30.spines.right.set_position(("outward", outward_right))
    ax30.set_ylabel("Temperature °C from const EEI  30", color=c30, fontname="Arial",fontsize=18)
    ax30.tick_params(axis="y", labelcolor=c30)
    ax30.set_ylim(y_30min, y_30max) #



# plot8_right_y_axe_for_C_31 ,  plot31_CO2_emission , cumulative CO2 emissions , line  402
def plot8_right_y_axe_for_C_31(ax31,right52): # 31.6 
    if right52 > 0:
        outward_right = right52
    else:
        outward_right =  ( plot31_CO2_emission * yr_60 ) - yr_150
    ax31.spines.right.set_position(("outward", outward_right))
    ax31.set_ylabel("cumulative CO2 emissions in Gt  plot410     31", color=c31, fontname="Arial",fontsize=18)
    ax31.tick_params(axis="y", labelcolor=c31)

def plot8_right_y_axe_for_C_32(ax32,right52): # 32.6 
    if right52 > 0:
        outward_right = right52
    else:
        outward_right =  ( plot32_CO2_emission * yr_60 ) - yr_150
    ax32.spines.right.set_position(("outward", outward_right))
    ax32.set_ylabel("cumulative CO2 emissions in Gt  plot410     32", color=c32, fontname="Arial",fontsize=18)
    ax32.tick_params(axis="y", labelcolor=c32)

# Earth Energy Imbalance W/m² moving average 48 month 
# plot8_right_y_axe_for_eei_42  plot42_EEI_48month   Earth Energy Imbalance     ,  line  383
def plot8_right_y_axe_for_eei_42(ax42,rightv): # 42.5
    outward_right =  ( plot42_EEI_48month *  yr_60 ) - yr_150
    ax42.spines.right.set_position(("outward", outward_right))
    #ax42.spines.right.set_position(("outward", 120))
    ax42.set_ylabel("Earth Energy Imbalance  in W/m²     plot470            42", color=c42, fontname="Arial",fontsize=18)
    ax42.tick_params(axis="y", labelcolor=c42)
    ax42.set_ylim(y_42min, y_42max) #

# Earth Energy Imbalance W/m² moving average 12 month EEI
def plot8_right_y_axe_for_eei_43(ax43,rightv): # 43.5
    outward_right =  ( plot43_eei_12month *  yr_60 ) - yr_150
    ax43.spines.right.set_position(("outward", outward_right))
    #ax43.spines.right.set_position(("outward", 120))
    ax43.set_ylabel("Earth Energy Imbalance  in W/m²     plot470            43", color=c43, fontname="Arial",fontsize=18)
    ax43.tick_params(axis="y", labelcolor=c43)
    ax43.set_ylim(y_43min, y_43max) #

def plot8_right_y_axe_for_44(ax44,rightv): # 43.5 part44_ceres_eei
    outward_right =  ( part44_ceres_eei *  yr_60 ) - yr_150
    ax44.spines.right.set_position(("outward", outward_right))
    ax44.set_ylabel("Earth Energy Imbalance  in W/m²     plot470            44", color=c44, fontname="Arial",fontsize=18)
    ax44.tick_params(axis="y", labelcolor=c44)
    ax44.set_ylim(y_44min, y_44max) #

#  OLR  W/m² moving average 48 month   plot45_OLR = 3
def plot8_right_y_axe_for_OLR_45(ax45,right62): # 62.5
    if plot45_OLR == 3:
        outward_right =  ( 2.5 *  yr_60 ) - yr_150
    elif plot45_OLR == 4:
        outward_right =  ( 3.7 *  yr_60 ) - yr_150
    else:
        outward_right =  ( plot45_OLR *  yr_60 ) - yr_150

    ax45.spines.right.set_position(("outward", outward_right))
    ax45.set_ylabel("Outgoing Longwave Radiation OLR in W/m²       45", color=c45, fontname="Arial",fontsize=18)
    ax45.tick_params(axis="y", labelcolor=c45)
    ax45.set_ylim(y_45min, y_45max) #

def plot8_right_y_axe_for_ASR_46(ax46,right62): # 62.5
    outward_right =  ( plot46_ASR *  yr_60 ) - yr_150
    ax46.spines.right.set_position(("outward", outward_right))
    ax46.set_ylabel("ASR=OLR+EEI AbsorbedSolarRadiation in W/m²  46", color=c46, fontname="Arial",fontsize=18)
    ax46.tick_params(axis="y", labelcolor=c46)
    ax46.set_ylim(y_46min, y_46max) #

def plot8_right_y_axe_for_47(ax47,right62): # 62.5
    outward_right =  ( plot47_albedo48 *  yr_60 ) - yr_150
    ax47.spines.right.set_position(("outward", outward_right))
    ax47.set_ylabel("Albedo in % per-cent   sw_out / sw_in  47", color=c47, fontname="Arial",fontsize=18)
    ax47.tick_params(axis="y", labelcolor=c47)
    ax47.set_ylim(y_47min, y_47max) #

def plot8_right_y_axe_for_T_48(ax48,right52): # 48.6 
    # ax48.spines.right.set_position(("outward", rightv))
    if right52 > 0:
        outward_right = right52
    else:
        outward_right =  ( plank48 * yr_60 ) - yr_150
    ax48.spines.right.set_position(("outward", outward_right))
    ax48.set_ylabel("plank feedback    48 ", color=c48, fontname="Arial",fontsize=18)
    ax48.tick_params(axis="y", labelcolor=c48)
    if plank48 == 2: # T axis already on the left
        print(f"plot 564: no need for second T axis  ={plank48} ")
        ax48.yaxis.set_ticks([])
        ax48.spines['right'].set_visible(False)
    else:    
       ax48.set_ylabel("Plank feedback  in W/m²        48", color=c48, fontname="Arial",fontsize=18)
       ax48.tick_params(axis="y", labelcolor=c48)

def plot8_right_y_axe_for_T_49(ax49,right52): # 48.6 
    # ax49.spines.right.set_position(("outward", rightv))
    if right52 > 0:
        outward_right = right52
    else:
        outward_right =  ( plot49 * yr_60 ) - yr_150
    ax49.spines.right.set_position(("outward", outward_right))
    ax49.set_ylabel("plank feedback    49 ", color=c49, fontname="Arial",fontsize=18)
    ax49.tick_params(axis="y", labelcolor=c49)
    if plot49 == 2: # T axis already on the left
        print(f"plot 564: no need for second T axis  ={plot49} ")
        ax49.yaxis.set_ticks([])
        ax49.spines['right'].set_visible(False)
    else:    
       ax49.set_ylabel("missing Plank feedback - OLR  in W/m²   49", color=c49, fontname="Arial",fontsize=18)
       ax49.tick_params(axis="y", labelcolor=c49)

def plot8_right_y_axe_for_delta_ppm_increase_52(ax52, df52,right52): # 52.4
    # growth data is different https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_gr_mlo.txt
    if right52 > 0:
        outward_right = right52
    else:
        outward_right =  ( plot52_delta_CO2_red_bars * yr_60 ) - yr_150
    ax52.spines.right.set_position(("outward", outward_right))
    # ax52.spines.right.set_position(("outward", right55))
    # bars = ax52.bar(df52["x_52_years"], df52["Delta_CO2"], width=0.7, alpha=0.5, color="red")
    ax52.bar(df52["x_52_years"], df52["Delta_CO2"], width=0.6, alpha=0.01, color=c52)
    ax52.set_ylabel("green bars: CO2 increase in ppm   p488      ", color=c52, fontname="Arial",fontsize=18) # fontweight="bold"
    ax52.tick_params(axis="y", labelcolor=c52, labelsize=12)
    ax52.set_ylim(y_52min, y_52max) # scale y axis3 right red   
    # end plot8_right_y_axe_for_delta_ppm_increase_52
  
def plot8_160_right_y_axe_55(ax55,pop_world): # 55.4 line 356
    ax55.spines.right.set_position(("outward", 210))
    ax55.plot(pop_world["Year"], pop_world["Population_Mrd"], marker="s", color=c55, label="Earth Population in Billion K2")
    ax55.set_ylabel("Earth Population in Billion  (plot359)   55", color=c55)
    ax55.tick_params(axis="y", labelcolor="green")
    ax55.set_ylim(y_55min, y_55max) #8
    # ax55.set_ylim(4, 9)

#  play_60_T_EA 
def plot8_right_y_axe_for_C_60(ax60,right60): # 60.5
    if play_60_T_E > 0 and line3_play == 60:
        outward_right =  ( 2.5 *  60 ) - yr_150
    elif play_60_T_E > 0 and line4_play == 60:
        outward_right =  ( 3.5 *  60 ) - yr_150
    else:
        outward_right =  ( 5 *  yr_60 ) - yr_150
    ax60.spines.right.set_position(("outward", outward_right))
    ax60.set_ylabel("Warming in °C from EEI   60", color=c60, fontname="Arial",fontsize=18)
    ax60.tick_params(axis="y", labelcolor=c60)
    ax60.set_ylim(y_60min, y_60max) #

#  play_61_EEI  W/m² moving average 48 month 
def plot8_right_y_axe_for_C_61(ax61,right61): # 61.5
    if line3_play == 61:
        outward_right =  ( 2.5 *  60 ) - yr_150
    elif line4_play == 61:
        outward_right =  ( 3.5 *  60 ) - yr_150
    else:
        outward_right =  ( 5 *  yr_60 ) - yr_150
    ax61.spines.right.set_position(("outward", outward_right))
    ax61.set_ylabel("EEI   [W/m2]       61", color=c61, fontname="Arial",fontsize=18)
    ax61.tick_params(axis="y", labelcolor=c61)
    ax61.set_ylim(y_61min, y_61max) #
    if print_debug > 9:
        print(f"plot614: ax61 outward_right {outward_right}  ")

#  play_62_EEA 
def plot8_right_y_axe_for_C_62(ax62,right62): # 62.5
    if play_62_EEA > 0 and line3_play == 62:
        outward_right =  ( 2.5 *  60 ) - yr_150
    elif play_62_EEA > 0 and line4_play == 62:
        outward_right =  ( 3.5 *  60 ) - yr_150
    else:
        outward_right =  ( 5 *  yr_60 ) - yr_150
    ax62.spines.right.set_position(("outward", outward_right))
    ax62.set_ylabel("EEA Earth Energy Accumulated in ZJ      62", color=c62, fontname="Arial",fontsize=18)
    ax62.tick_params(axis="y", labelcolor=c62)
    ax62.set_ylim(y_62min, y_62max) #

# play_63_CB 
def plot8_right_y_axe_for_C_63(ax63,right52): # 63.5
     if right52 > 0:
        outward_right = right52
     elif play_63_CB > 0 and line3_play == 63:
        outward_right =  ( 2.5 *  yr_60 ) - yr_150
     elif play_63_CB > 0 and line4_play == 63:
        outward_right =  ( 3.5 *  yr_60 ) - yr_150
     else:
        outward_right =  ( play_63_CB * yr_60 ) - yr_150
     ax63.spines.right.set_position(("outward", outward_right))
     ax63.set_ylabel("Cummulative CO2 emissions in GtCO2    63", color=c63, fontname="Arial",fontsize=18)
     ax63.tick_params(axis="y", labelcolor=c63)

# play_64_ASR_anomaly
def plot8_right_y_axe_for_C_64(ax64,right62): # 62.5
    if right62 > 0:
        outward_right = right62
    elif play_64_ASR_anomaly > 0 and line3_play == 64:
        outward_right =  ( 2.5 *  yr_60 ) - yr_150
    elif play_64_ASR_anomaly > 0 and line4_play == 64:
        outward_right =  ( 3.5 *  yr_60 ) - yr_150
    else:
       outward_right =  ( 5 *  yr_60 ) - yr_150
    ax64.spines.right.set_position(("outward", outward_right))
    ax64.set_ylabel("ASR Anomaly [W/m2]     64", color=c64, fontname="Arial",fontsize=18)
    ax64.tick_params(axis="y", labelcolor=c64)
    ax64.set_ylim(y_64min, y_64max) #

# play_65_ASR
def plot8_right_y_axe_for_C_65(ax65,right62): # 62.5
    outward_right =  ( 3 *  yr_60 ) - yr_150
    if right62 > 0:
        outward_right = right62
    elif play_65_ASR > 0 and line3_play == 65:
        outward_right =  ( 2.5 *  yr_60 ) - yr_150
    elif play_65_ASR > 0 and line4_play == 65:
        outward_right =  ( 3.5 *  yr_60 ) - yr_150
    elif play_65_ASR > 0 and line3_play == 8:
        outward_right =  ( 2.5 *  yr_60 ) - yr_150 +1
    else:
        outward_right =  ( 5 *  yr_60 ) - yr_150
    ax65.spines.right.set_position(("outward", outward_right))
    ax65.set_ylabel("ASR  in W/m²       65", color=c65, fontname="Arial",fontsize=18)
    ax65.tick_params(axis="y", labelcolor=c65)
    ax65.set_ylim(y_65min, y_65max) #

# play_66_OLR  W/m² moving average 48 month 
def plot8_right_y_axe_for_C_66(ax66,right62): # 66.50
    if play_66_OLR > 0 and line3_play == 66:
        outward_right =  ( 2.5 *  yr_60 ) - yr_150
    elif play_66_OLR > 0 and line4_play == 67:
        outward_right =  ( 3.5 *  yr_60 ) - yr_150
    else:
        outward_right =  ( 5 *  yr_60 ) - yr_150
    ax66.spines.right.set_position(("outward", outward_right))
    ax66.set_ylabel("OLR Outgoing Longwave Radiation in W/m²       66", color=c66, fontname="Arial",fontsize=18)
    ax66.tick_params(axis="y", labelcolor=c66)
    ax66.set_ylim(y_66min, y_66max) #

# play_67_albedo  W/m² moving average 48 month 
def plot8_right_y_axe_for_C_67(ax67,right62): # 67.50
    if play_67_albedo > 0 and line3_play == 67:
        outward_right =  ( 2.5 *  yr_60 ) - yr_150
    elif play_67_albedo > 0 and line4_play == 67:
        outward_right =  ( 3.5 *  yr_60 ) - yr_150
    else:
        outward_right =  ( 5 *  yr_60 ) - yr_150
    ax67.spines.right.set_position(("outward", outward_right))
    ax67.set_ylabel("Albedo (earth darkening) in %     67", color=c67, fontname="Arial",fontsize=18)
    ax67.tick_params(axis="y", labelcolor=c67)
    ax67.set_ylim(y_67min, y_67max) #

#  moving average 48 month 
def plot8_right_y_axe_for_C_68(ax68,right62): # 68.50
    if play68_ERA > 0 and line3_play == 68:
        outward_right =  ( 2.5 *  60 ) - yr_150
    elif play68_ERA > 0 and line4_play == 68:
        outward_right =  ( 3.5 *  60 ) - yr_150
    elif play68_ERA > 0 and line5_play == 68:
        outward_right =  ( 4.5 *  60 ) - yr_150
    else:
       outward_right =  ( 3 *  yr_60 ) - yr_150
    ax68.spines.right.set_position(("outward", outward_right))
    ax68.set_ylabel("ERA5 Temperature in °C     68", color=c68, fontname="Arial",fontsize=18)
    ax68.tick_params(axis="y", labelcolor=c68)
    ax68.set_ylim(y_68min, y_68max) #

# play69_AA
def plot8_right_y_axe_for_C_69(ax69,right62):       # 69.74 plotting.py 562
    if right62 > 0:
        outward_right = right62
    elif play69_AA > 0 and line3_play == 69:        # 69.77 configure right y axis line 3
        outward_right =  ( 2.5 *  yr_60 ) - yr_150  # 69.78
    elif play69_AA > 0 and line4_play == 69:        # 69.79
        outward_right =  ( 3.5 *  yr_60 ) - yr_150
    else:                                           # 69.80
       outward_right =  ( 5 *  yr_60 ) - yr_150
    ax69.spines.right.set_position(("outward", outward_right))  # 69.81
    ax69.set_ylabel("Albedo Anomaly [W/m2]     69", color=c69, fontname="Arial",fontsize=18) # 69.82 label the right y axis
    ax69.tick_params(axis="y", labelcolor=c69)    # 69.83 label the right y axis
    ax69.set_ylim(y_69min, y_69max)               # 69.84 scale the right y axis plotting.py 574



# 71.57 call plotting.px line 520
def plot8_right_y_axe_for_T_71(ax71,right52): # 71.6 plot71_temperature
    if right52 > 0:
        outward_right = right52
    elif plot71_temperature == 3: # 71.61 scale for line 3 the first y axis on the left
        outward_right =  ( 2.5 * yr_60 ) - yr_150
    elif plot71_temperature == 4: # 71.62 scale for line 4 the second y axis on the left
            outward_right =  ( 4.5 * yr_60 ) - yr_150    
    else: # 71.62 scale for 
        outward_right =  ( plot71_temperature * yr_60 ) - yr_150
    # 71.67    
    ax71.spines.right.set_position(("outward", outward_right))    # 71.67 
    ax71.set_ylabel("Temperature in °C    71", color=c71, fontname="Arial",fontsize=18)  # 71.68
    ax71.tick_params(axis="y", labelcolor=c71)   # 71.70 
    ax71.set_ylim(y_71min, y_71max) # 71.72 the plotted values outside the graph y xis


# 71.57 call plotting.px line 538
def plot8_right_y_axe_for_T_72(ax72,right52): # 72.6 plot71_temperature
    if right52 > 0:
        outward_right = right52
    elif plot72_AESS_T == 3: # 71.61 scale for line 3 the first y axis on the left
        outward_right =  ( 2.5 * yr_60 ) - yr_150
    elif plot72_AESS_T == 4: # 71.62 scale for line 4 the second y axis on the left
            outward_right =  ( 4.5 * yr_60 ) - yr_150    
    else: # 71.62 scale for 
        outward_right =  ( plot72_AESS_T * yr_60 ) - yr_150
    # 71.67    
    ax72.spines.right.set_position(("outward", outward_right))    # 71.67 
    ax72.set_ylabel("Temperature in °C    72", color=c72, fontname="Arial",fontsize=18)  # 71.68
    ax72.tick_params(axis="y", labelcolor=c72)   # 71.70 
    ax72.set_ylim(y_72min, y_72max) # 71.72 the plotted values outside the graph y xis

# 72.57 call plotting.px line 538
def plot8_right_y_axe_for_T_73(ax73,right52): # 72.6 plot72_temperature
    if right52 > 0:
        outward_right = right52
    elif plot73_ECS_T == 3: # 72.61 scale for line 3 the first y axis on the left
        outward_right =  ( 2.5 * yr_60 ) - yr_150
    elif plot73_ECS_T == 4: # 72.62 scale for line 4 the second y axis on the left
            outward_right =  ( 4.5 * yr_60 ) - yr_150    
    else: # 73.62 scale for 
        outward_right =  ( plot73_ECS_T * yr_60 ) - yr_150
    # 73.67    
    ax73.spines.right.set_position(("outward", outward_right))    # 73.67 
    ax73.set_ylabel("Temperature in °C    73", color=c73, fontname="Arial",fontsize=18)  # 73.68
    ax73.tick_params(axis="y", labelcolor=c73)   # 72.70 
    ax73.set_ylim(y_73min, y_73max) # 73.72 the plotted values outside the graph y xis



# plot8_right_y_axe_for_T_74 ,     plot74_GIS_T  ,   GISS Temperature         ,  line  421
def plot8_right_y_axe_for_T_74(ax74,right52): # 74.6 
    # ax74.spines.right.set_position(("outward", rightv))
    if right52 > 0:
        outward_right = right52
    else:
        outward_right =  ( plot74_GIS_T * yr_60 ) - yr_150
    ax74.spines.right.set_position(("outward", outward_right))
    ax74.set_ylabel("Temperature in °C   GISS     74 ", color=c74, fontname="Arial",fontsize=18)
    ax74.tick_params(axis="y", labelcolor=c74)
    if plot74_GIS_T == 2: # T axis already on the left
        print(f"plot 564: no need for second T axis  ={plot74_GIS_T} ")
        ax74.yaxis.set_ticks([])
        ax74.spines['right'].set_visible(False)
    else:    
       ax74.set_ylabel("Temperature in °C        plot508      74", color=c74, fontname="Arial",fontsize=18)
       ax74.tick_params(axis="y", labelcolor=c74)


# plot8_right_y_axe_for_T_75 ,     linear_41_75  ,   Hansen 0.41°C         ,  line  581
def plot8_right_y_axe_for_T_75(ax75,right52): # 75.6 
    # ax75.spines.right.set_position(("outward", rightv))
    if right52 > 0:
        outward_right = right52
    else:
        outward_right =  ( linear_41_75 * yr_60 ) - yr_150
    # ax75.spines.right.set_position(("outward", outward_right))
    if plot74_GIS_T == 2: # T axis already on the left
        print(f"plot 474: no need for second T axis linear_41_75 ={linear_41_75} ")
        ax75.yaxis.set_ticks([])
        ax75.spines['right'].set_visible(False)
    else:    
       ax75.spines.right.set_position(("outward", outward_right))
       ax75.set_ylabel("Temperature in °C        plot589          75", color=c75, fontname="Arial",fontsize=18)
       ax75.tick_params(axis="y", labelcolor=c75)
   

# plot8_right_y_axe_for_T_76 ,     plot76_my_T  ,   my quadratic   ,  line  584
def plot8_right_y_axe_for_T_76(ax76,right52): # 76.6 
    # ax76.spines.right.set_position(("outward", rightv))
    if right52 > 0:
        outward_right = right52
    elif plot76_my_T == 3: # 76.61 scale for line 3 the first y axis on the left
        outward_right =  ( 2.5 * yr_60 ) - yr_150
    else:
        outward_right =  ( plot76_my_T * yr_60 ) - yr_150
    ax76.spines.right.set_position(("outward", outward_right))
    ax76.set_ylabel("Temperature in °C     76", color=c76, fontname="Arial",fontsize=18)
    ax76.tick_params(axis="y", labelcolor=c76)
    
# plot8_right_y_axe_for_T_77 ,     plot_T_77    ,   my quadratic   ,  line  604
def plot8_right_y_axe_for_T_77(ax77,right52): # 77.6 
    if right52 > 0:
        outward_right = right52
    elif plot_T_77 == 3: # 76.61 scale for line 3 the first y axis on the left
        outward_right =  ( 2.5 * yr_60 ) - yr_150
    else:
        outward_right =  ( plot_T_77 * yr_60 ) - yr_150
    ax77.spines.right.set_position(("outward", outward_right))
    if plot_T_77 == 2: # T axis already on the left
        print(f"plot 496: no need for second T axis on the right ax77 ={plot_T_77} {'='*2}")
        ax77.yaxis.set_ticks([])
        ax77.spines['right'].set_visible(False)
    else:    
       ax77.set_ylabel("Temperature in °C        plot635         77", color=c77, fontname="Arial",fontsize=18)
       ax77.tick_params(axis="y", labelcolor=c77)

def plot8_right_y_axe_for_T_78(ax78,right52): # 78.6 
    if right52 > 0:
        outward_right = right52
    elif plot_T_78 == 3: # 76.61 scale for line 3 the first y axis on the left
        outward_right =  ( 2.5 * 60 ) - yr_150
    elif plot_T_78 == 4: # 76.61 scale for line 3 the first y axis on the left
        outward_right =  ( 3.5 * 60 ) - yr_150
    else:
        outward_right =  ( plot_T_78 * yr_60 ) - yr_150
    ax78.spines.right.set_position(("outward", outward_right))
    if plot_T_78 == 2: # T axis already on the left
        print(f"plot 651: no need for second T axis on the right ax78 ={plot_T_78} {'='*2}")
        ax78.yaxis.set_ticks([])
        ax78.spines['right'].set_visible(False)
    else:    
       ax78.set_ylabel("Temperature in °C  Tom Harris     78", color=c78, fontname="Arial",fontsize=18)
       ax78.tick_params(axis="y", labelcolor=c78)


#  moving average 48 month 
def plot8_right_y_axe_for_C_79(ax79,right79): # 79.50
    if era365_79 > 0 and line3_play == 79:
        outward_right =  ( 2.5 *  60 ) - yr_150
    elif era365_79 > 0 and line4_play == 79:
        outward_right =  ( 3.5 *  60 ) - yr_150
    elif era365_79 > 0 and line5_play == 79:
        outward_right =  ( 4.5 *  60 ) - yr_150
    else:
       outward_right =  ( 3 *  yr_60 ) - yr_150
    ax79.spines.right.set_position(("outward", outward_right))
    ax79.set_ylabel("ERA5 Temperature in °C     79", color=c79, fontname="Arial",fontsize=18)
    ax79.tick_params(axis="y", labelcolor=c79)
    ax79.set_ylim(y_79min, y_79max) #


      
# plot_9_create_all_plots(ax1, data): line 436 600
def plot_9_create_all_plots(ax1, data):
    """Create all plots based on configuration"""
    # plot22_CO2_Mauna_Loa                       line 530
    if plot22_CO2_Mauna_Loa > 0:
        if plot22_CO2_Mauna_Loa == 2:
           # Plot on the left axis (ax1) instead of creating a right axis
           ax1.plot(data['co2']["year"], data['co2']["co2_ppm"], 'o', 
                  label="CO2 K22", color=c22, linewidth=3)
        else:
           ax22 = ax1.twinx()
           if print_debug > 19:
              print(f"plot_366: plot22_CO2_Mauna_Loa 22.4 ={plot22_CO2_Mauna_Loa}")
              print(f"plot_367: Last 3 CO2 rows: {data['co2'][-3:] if len(data['co2']) >= 3 else data['co2']}")
           ax22.plot(data['co2']["year"], data['co2']["co2_ppm"], 'o', 
                  label="T GIS K22", color=c22, linewidth=3)
           ax22.tick_params(axis="y", labelcolor=c22)
           ax22.set_ylim(y_min, y_max)
           if plot22_CO2_Mauna_Loa > 2:
              plot8_right_y_axe_for_ppm_22( ax22 , 0 ) # 22.4
    
    # -----------------------------
    # plot23_Glen_CO2 = 0.013t² - 51t + 49,536 in dark blue 
    # source a plot with the formula explained in a thread
    # source https://x.com/Gergyl/status/1810632238230589564
    # -----------------------------
    # CO₂ function CO2 = 0.013t² - 51t + 49,536
    def co3_ppm(t): # 23.2
        """Glen CO2 model"""
        return 0.0132251 * t**2 - 51.0337 * t + 49536.7

    # 2.3.2 years as x values 1960 to 3000
    if plot23_Glen_CO2 > 0: # 23.4 create the plot  ax22.set_ylim(y_min, y_max)
       years23 = np.arange(x_frame1_min, x_frame1_max +1 )
       co23_values = co3_ppm(years23)
       # 2.3.3. Create DataFrame for convenience
       df23 = pd.DataFrame({
                 "Year3": years23,
                 "Modeled3": co23_values
                  })
       # 2.3.7
       if plot23_Glen_CO2 == 2:
           # Plot on the left axis (ax1) instead of creating a right axis
           ax1.plot(df23["Year3"], df23["Modeled3"], '--', 
               label="Glen formula CO2= 0.0132t² - 51t + 49,536 K6", color=c23, linewidth=3)                
       else:
           ax23 = ax1.twinx()
           ax23.plot(df23["Year3"], df23["Modeled3"], '--', label="Glen formula CO2= 0.0132t² - 51t + 49,536 K6", color=c23, linewidth=3)
           ax23.tick_params(axis="y", labelcolor="green")
           ax23.set_ylim(y_min, y_max) # scale
           if plot23_Glen_CO2 > 2:
              plot8_right_y_axe_for_ppm_23( ax23 , 0 ) # 
    # end part 2.3 CO2

    # plot25_long_CO2, NOAA 800_000 year ice data,  plot_9_create_all_plots() ,   line 447 
    # plot25_long_CO2 = 3 # 2, 3 print -800 000 years ppm CO2 file
    # https://ourworldindata.org/grapher/co2-long-term-concentration?overlay=download-data
    # Data sources: NOAA Global Monitoring Laboratory - Trends in Atmospheric Carbon Dioxide (2026)EPA 
    # based on various sources (2022) – with major processing by Our World in Data
    # -----------------------------
    # part 2.5 plot CO2 # plot_9 line 453
    blue25_text="green: CO2 NOAA 800_000 year ice data 25"
    if plot25_long_CO2 > 0 : # 74.4
        df25 = pd.read_csv("read_csv/_25_ppm_long.csv") # our world in data file
        long_co25 = (
                 df25[df25["Entity"] == "World"][["Year25", "ppm25"]]
                 .query("-10 <= Year25 <= 2026")
                 .sort_values("Year25")
                 .reset_index(drop=True)
                 )
        if plot25_long_CO2 == 2:
           # Plot on the left axis (ax1) instead of creating a right axis
           ax1.plot(df25["Year25"], df25["ppm25"], '--', 
                  label="plot25_long_CO2", color=c25, linewidth=3)
        else:
           ax25 = ax1.twinx()
           ax25.plot(df25["Year25"], df25["ppm25"], '--', 
                  label="plot25_long_CO2", color=c25, linewidth=3)
           ax25.tick_params(axis="y", labelcolor=c25)
           ax25.set_ylim(y_min, y_max) # scale
           if plot25_long_CO2 > 2:
              plot8_right_y_axe_for_ppm_25( ax25 , 0 ) # 22.4

    # ax78.plot(df78["Year78"], df78["Modeled78"], '--', label="T formula CO2=  K78", color=c78, linewidth=3)
    if plot28_E_T > 0:
       if line2_play == 28:
           # Plot on the left axis (ax1) instead of creating a right axis
           ax1.plot(data['ceres_28']["digital_date"], data['ceres_28']["T_E"], '--', 
                             label="EEI K28", color=c28, linewidth=2)
           # The left axis is already configured in plot_1_axe
       else:
         ax28 = ax1.twinx()
         ax28.plot(data['ceres_28']["digital_date"], data['ceres_28']["T_E"], ':', 
                  label="EEI K28", color=c28, linewidth=2)
         ax28.tick_params(axis="y", labelcolor=c28)
         ax28.set_ylim(y_28min, y_28max)
         if print_debug > 9:
           print(f"plot_1242: ax28 28.8 ={plot28_E_T}")
         if plot28_E_T > 2 and frame1 < 99:
           plot8_right_y_axe_for_C_28( ax28 , 0 ) # 28.4 line 967

    if plot29_ETq > 0:
       if line2_play == 29:
           # Plot on the left axis (ax1) instead of creating a right axis
           ax1.plot(data['ceres_29']["digital_date"], data['ceres_29']["T_E"], '--', 
                             label="EEI K29", color=c29, linewidth=2)
           # The left axis is already configured in plot_1_axe
       else:
         ax29 = ax1.twinx()
         ax29.plot(data['ceres_29']["digital_date"], data['ceres_29']["T_E"], '--', 
                  label="EEI K29", color=c29, linewidth=2)
         ax29.tick_params(axis="y", labelcolor=c29)
         ax29.set_ylim(y_29min, y_29max)
         if print_debug > 9:
           print(f"plot_923: ax29 29.8 ={plot29_ETq}")
         if plot29_ETq > 2 and frame1 < 99:
           plot8_right_y_axe_for_C_29( ax29 , 0 ) # 29.4 line 967

    if plot30_c > 0:
       if line2_play == 30:
           # Plot on the left axis (ax1) instead of creating a right axis
           ax1.plot(data['ceres_30']["digital_date"], data['ceres_30']["T_E"], '--', 
                             label="EEI K30", color=c30, linewidth=2)
           # The left axis is already configured in plot_1_axe
       else:
         ax30 = ax1.twinx()
         ax30.plot(data['ceres_30']["digital_date"], data['ceres_30']["T_E"], '--', 
                  label="EEI K30", color=c30, linewidth=2)
         ax30.tick_params(axis="y", labelcolor=c30)
         ax30.set_ylim(y_30min, y_30max)
         if print_debug > 9:
           print(f"plot_923: ax30 30.8 ={plot30_c}")
         if plot30_c > 2 and frame1 < 99:
           plot8_right_y_axe_for_C_30( ax30 , 0 ) # 30.4 line 967


    # plot31_CO2_emission summed  co2_cumul.csv   Entity,Code,Year,Cumula           , line 603
    # https://ourworldindata.org/grapher/cumulative-co-emissions?country=~OWID_WRL&overlay=download-data
    # 3.4.0 Entity,Code,Year,Cumulat
    if plot31_CO2_emission > 0: # 31.7
        df31 = pd.read_csv("read_csv/_31_co2_cummulative_GtCO2.csv") 
        if plot31_CO2_emission == 2:
           # Plot on the left axis (ax1) instead of creating a right axis
           ax1.plot(df31["Year"], df31["GtCO2"], marker="o",  color=c31, 
                    label="plot31_CO2_emission")
        else:
           ax31 = ax1.twinx()
           ax31.plot(df31["Year"], df31["GtCO2"], marker="o",  color=c31, 
                    label="plot31_CO2_emission")
           ax31.tick_params(axis="y", labelcolor=c31)
           ax31.set_ylim(y_Gmin, y_Gmax) # best scaling 2000 GtCO2
           if plot31_CO2_emission > 2:
              plot8_right_y_axe_for_C_31(ax31,0) # 31.5 line 500

    # https://ourworldindata.org/grapher/cumulative-co-emissions?country=~OWID_WRL&overlay=download-data
    # 3.4.0 Entity,Code,Year,Cumulat
    if plot32_CO2_emission > 0: # 32.7
        df32 = pd.read_csv("read_csv/_31_co2_cummulative_GtCO2.csv") 
        # processed file from 5_CO2_EEI_T/main 63play_63_CB=5 cumulative 1750 to 2024 word of data
        # "work/_63b.csv has 5 columns Year,Cumulative CO₂ emissions, GtCO2 and GtC
        if plot32_CO2_emission == 2:
           # Plot on the left axis (ax1) instead of creating a right axis
           ax1.plot(df32["Year"], df32["GtC"], marker="o",  color=c32, linewidth=3, label="plot32_CO2_emission")
        else:
           ax32 = ax1.twinx()
           ax32.plot(df32["Year"], df32["GtC"], marker="o",  color=c32, linewidth=3, label="plot32_CO2_emission")
           ax32.tick_params(axis="y", labelcolor=c32)
           ax32.set_ylim(y_32min, y_32max) # best scaling 2000 GtC
           if plot32_CO2_emission > 2:
              plot8_right_y_axe_for_C_32(ax32,0) # 32.5 line 500
        print("plot_705: plot32_CO2_emission = ", plot32_CO2_emission) # 32.7 plot 32
         



    if plot34_CO2_emission > 0: # 34.2
        ax34 = ax1.twinx()
        print34_text ="purple dots: cumulative CO2 emissions Carbon Brief 34 mode "
        # plot34_CO2_emission_mode = 1, read self made csv 2000 GtCO2
        # plot34_CO2_emission_mode = 2, read csv 2000 000 000 000 tCO2
        # plot34_CO2_emission_mode = 3, read csv 2000 GtCO2 csv_read/csv_34a3_cumulative-co-emissions.csv 1750 to 2024
        # plot34_CO2_emission_mode = 4, read csv 2000 GtCO2
        # plot34_CO2_emission_mode = 5
        #first_digit = int(str(plot34_CO2_emission)[0]) # print in row
        #second_digit = int(str(plot34_CO2_emission)[1])
        #plot34_CO2_emission = first_digit
        #plot34_CO2_emission_mode = second_digit
        print34_text = print34_text + str(plot34_CO2_emission_mode)
        # 3.4.mode 1 
        if plot34_CO2_emission_mode == 1: # 34.2   mode 1
           df34a = pd.read_csv("read_csv/csv_34a1_co2_world_generated.csv") # processed file
           print("plot_304: mode 1 plot34_CO2_emission = ", plot34_CO2_emission) # 34.3.1
        elif plot34_CO2_emission_mode == 2:   # 34.2   mode 2
           df34b = pd.read_csv("read_csv/csv_34a2_co2_sum.csv") # our world in data file
           co2_sum_world = (
              df34b[df34b["Entity"] == "World"][["Year34", "Cumulat"]]
              .query("1960 <= Year34 <= 2026")
              .sort_values("Year34")
              .reset_index(drop=True)
              )
           # 3.4.2 in Gt CO2
           co2_sum_world["GCumulat"] = co2_sum_world["Cumulat"] / 1e9
           print("co2_cumul 2  df34b")
           print(co2_sum_world.head(2))
        elif plot34_CO2_emission_mode == 3:  # 34.2 .mode 3
           print("plot_318: mode 3 plot34_CO2_emission = ", plot34_CO2_emission) # 34.3.3
           df34b = pd.read_csv("read_csv/csv_34a3_cum_co2.csv") # our world in data file
           co2_sum_world = (
              df34b[df34b["Entity"] == "World"][["Year", "Cumulat"]]
              .query("1750 <= Year <= 2026")
              .sort_values("Year")
              .reset_index(drop=True)
              )
           # 3.4.3 in Gt CO2
           co2_sum_world["GCumulat"] = (co2_sum_world["Cumulat"] / 1e9).astype(int)
           x34years = df34b["Year"]
           cumulative_gt = co2_sum_world["GCumulat"]
           print(co2_sum_world.tail(5))
           print("plot_332: mode 3 plot34_CO2_emission = ", plot34_CO2_emission) # 34.3
        elif plot34_CO2_emission_mode == 4:  # 3.4.mode 5
           df34b = pd.read_csv("read_csv/csv_34a3_cum_co2.csv") # our world in data file
           co2_sum_world = (
              df34b[df34b["Entity"] == "World"][["Year", "Cumulat"]]
              .query("1750 <= Year <= 2026")
              .sort_values("Year")
              .reset_index(drop=True)
              )
           # 3.4.4 in Gt C    round GCumulat to integer
           co2_sum_world["CCumulat"] = (co2_sum_world["Cumulat"] / 1e9 * 12 / 44 )
           x34_year = df34b["Year"]
           y_sum_gt = co2_sum_world["CCumulat"]
        else:  # 3.4.mode 9
           df34b = pd.read_csv("co2_cumul.csv") # our world in data file
           co2_sum_world = (
              df34b[df34b["Entity"] == "World"][["Year34", "Cumulat"]]
              .query("1960 <= Year34 <= 2026")
              .sort_values("Year34")
              .reset_index(drop=True)
              )
           # print("plot34_CO2_emission_mode 0  df34b")
           # print(co2_sum_world.head(10))
           # 3.4.4 in Gt CO2
           co2_sum_world["GCumulat"] = co2_sum_world["Cumulat"] / 1e9
           print(co2_sum_world.head(2))
           #   Year34       Cumulat   GCumulat
           # 0    1960  308396160000  308.39616
           # 1    1961  317811160000  317.81116
           # how to save co2_sum_world with column GCumulat as csv file
           # save CSV
           # co2_sum_world.to_csv("co2_sum_world.csv", index=False)
           ax34 = ax1.twinx()
        if plot34_CO2_emission_mode == 1:       # df34a = pd.read_csv("co2_sum_world.csv")
              ax34.plot(df34a["Year34"], df34a["GCumulat"], marker="o",  color=c34, label="plot34_CO2_emission")
              ax34.tick_params(axis="y", labelcolor=c34)
              ax34.set_ylim(y_Gmin, y_Gmax) # best scaling 2000 GtCO2
        elif plot34_CO2_emission_mode == 2:
              ax34.plot(df34b["Year34"], df34b["Cumulat"], marker="o",  color=c34, label="plot34_CO2_emission")
              ax34.tick_params(axis="y", labelcolor=c34)
              ax34.set_ylim(0, 2000000000000) #8
        elif plot34_CO2_emission_mode == 3:
              ax34.plot(co2_sum_world["Year"], co2_sum_world["GCumulat"], marker="o",  color=c34, label="plot34_CO2_emission")
              ax34.tick_params(axis="y", labelcolor=c34)
              ax34.set_ylim(300, 800) # best scaling 2000 GtCO2
        elif plot34_CO2_emission_mode == 4: 
              ax34.set_ylabel("cumulative emission in GtC  34 mode 4", color=c34,
                   fontname="Arial",fontsize=20,
                   labelpad=1   # smaller = closer to y axis
                   )
              ax34.plot(co2_sum_world["Year"], co2_sum_world["CCumulat"], marker="o",  color=c34, label="plot34_CO2_emission")
              ax34.tick_params(axis="y", labelcolor=c34)
              # ax34.set_ylim(0, 1000) # best scaling 500 GtC
              ax34.set_ylim(y_34min, y_34max) # best scaling 500 GtC
      
        else:
              ax34.plot(df34b["Year"], df34b["Cumulat"], marker="o",  color=c34, label="plot34_CO2_emission")
              ax34.tick_params(axis="y", labelcolor=c34)
              ax34.set_ylim(0, 2000000000000) #8
        #end 3.4

    # plot42_EEI_48month  Earth Energy Imbalance W/m² running average over 48 months line 748
    if plot42_EEI_48month > 0:
        if plot42_EEI_48month == 2:
           # Plot on the left axis (ax1) instead of creating a right axis
           ax1.plot(data['ceres_42']["decimal_year"], data['ceres_42']["EEI"], '-', 
                   label="EEI K42", color=c42, linewidth=4)
           # The left axis is already configured in plot_1_axe
        else:
           ax42 = ax1.twinx()
           ax42.plot(data['ceres_42']["decimal_year"], data['ceres_42']["EEI"], '-', 
                  label="EEI K42", color=c42, linewidth=4)
           ax42.tick_params(axis="y", labelcolor=c42)
           ax42.set_ylim(y_Emin, y_Emax)
           if plot42_EEI_48month > 2:
              plot8_right_y_axe_for_eei_42( ax42 , 0 )
   
    if plot43_eei_12month > 0 and 'ceres_43' in data: # 43.2
        if plot43_eei_12month == 2:
           ax1.plot(data['ceres_43']["decimal_year"], data['ceres_43']["EEI"], '-', 
                  label="EEI K41", color=c43, linewidth=2)
           # The left axis is already configured in plot_1_axe
        else:
           ax43 = ax1.twinx()
           ax43.plot(data['ceres_43']["decimal_year"], data['ceres_43']["EEI"], '-', 
                  label="EEI K41", color=c43, linewidth=2)
           ax43.tick_params(axis="y", labelcolor=c43)
           ax43.set_ylim(y_43min, y_43max)
           # plot8_right_y_axe_for_eei_42        plot42_EEI_48month                       ,   line  812
           if plot43_eei_12month > 2:
              plot8_right_y_axe_for_eei_43( ax43 , 0 ) # 43.4 line 460
        if print_debug > 9:
           print(f"plot_810: ax43 43.4 ={plot43_eei_12month}")
        
    if part44_ceres_eei > 0 and 'ceres_custom' in data:
        if part44_ceres_eei == 2:
                ax1.plot(data['ceres_custom']["decimal_year"], data['ceres_custom']["EEI"], '-', 
                                                        label="EEI K44", color=c44, linewidth=2)
                # The left axis is already configured in plot_1_axe
        else:
            ax44 = ax1.twinx()
            ax44.plot(data['ceres_custom']["decimal_year"], data['ceres_custom']["EEI"], '-', 
                                     label="EEI K44", color=c44, linewidth=2)
            ax44.tick_params(axis="y", labelcolor=c44)
            ax44.set_ylim(y_44min, y_44max)
            # plot8_right_y_axe_for_eei_42        plot42_EEI_48month                       ,   line  812
            if part44_ceres_eei > 2:
                plot8_right_y_axe_for_44( ax44 , 0 ) # 
        if print_debug > 9:
           print(f"plot_854: ax44 44.7 ={part44_ceres_eei}")

    if plot45_OLR > 0:
        if plot45_OLR == 2:
           ax1.plot(data['ceres_45']["decimal_year"], data['ceres_45']["OLR48"], '-',
                  label="OLR K45", color=c45, linewidth=4)
           # The left axis is already configured in plot_1_axe
        else:
           ax45 = ax1.twinx()
           ax45.plot(data['ceres_45']["decimal_year"], data['ceres_45']["OLR48"], '-.',    # '-.'  ':' : Gepunktete Linie (Dotted)
                  label="OLR K45", color=c45, linewidth=4)
           ax45.tick_params(axis="y", labelcolor=c45)
           ax45.set_ylim(y_45min, y_45max)
           if plot45_OLR > 2:
              plot8_right_y_axe_for_OLR_45( ax45 , 0 ) # 45.4 line 450

    # plot46_ASR  ASR=OLR+EEI AbsorbedSolar Radiation W/m² running average over 48 months line 793
    if plot46_ASR > 0:
        if plot46_ASR == 2:
           # Plot on the left axis (ax1) instead of creating a right axis
           ax1.plot(data['ceres_46']["decimal_year"], data['ceres_46']["ASR48"], '-', 
                  label="OLR K46", color=c46, linewidth=4)
           # The left axis is already configured in plot_1_axe
        else:
           ax46 = ax1.twinx()
           ax46.plot(data['ceres_46']["decimal_year"], data['ceres_46']["ASR48"], '-', 
                  label="OLR K46", color=c46, linewidth=4)
           ax46.tick_params(axis="y", labelcolor=c46)
           ax46.set_ylim(y_46min, y_46max)
           # plot8_right_y_axe_for_eei_42        plot42_EEI_48month                       ,   line  812
           if plot46_ASR > 2:
              plot8_right_y_axe_for_ASR_46( ax46 , 0 ) # 45.4 line 450
    if plot47_albedo48 > 0:
        if plot47_albedo48 == 2:
           # Plot on the left axis (ax1) instead of creating a right axis
           ax1.plot(data['ceres_47']["decimal_year"], data['ceres_47']["albedo48"], '-', 
                  label="ASR K47", color=c47, linewidth=4)
           # The left axis is already configured in plot_1_axe
        else:
           ax47 = ax1.twinx()
           ax47.plot(data['ceres_47']["decimal_year"], data['ceres_47']["albedo48"], '-', 
                             label="OLR K47", color=c47, linewidth=4)
           ax47.tick_params(axis="y", labelcolor=c47)
           # ax74.plot(data['Global Mean']["Year"], data['Global Mean']["Global Mean"]+0.3, '-', 
           # https://jimehansen.substack.com/p/2026-on-track-for-warmest-year
           # Fig. 2. Earth’s satellite-observed ab# sorbed solar radiation (ASR) and 
           # relative to their 2000-2010 averages
           # plotting line 813 ["ASR"]-0.8  add 0,5 W to ASR CERES data
           ax47.set_ylim(y_47min, y_47max)
           if plot47_albedo48 > 2:
              plot8_right_y_axe_for_47( ax47 , 0 ) # 47.4 line 844
    if plank48 > 0 : # 74.4
        # if plank48 == 2:
           #ax48.plot(data['plank4']["decimal_year"], (data['plank4']["temp_average"] - 0.74) * 3.22, ':',
           #       label="T GIS K74", color=c74, linewidth=3)
        # else:   ax48.plot(data['plank4']["decimal_year"], data['plank4']["temp_average"]-0.74, '-', 
        # ax48.plot(data['plank4']["decimal_year"], (data['plank4']["temp_average"] - 0.74) * 3.22, ':', 
           ax48 = ax1.twinx()
           ax48.plot(data['plank4']["decimal_year"], (data['plank4']["temp_average"] - 0.7) * 3.22, '-.', 
                  label="T plank4", color=c48, linewidth=3)
           ax48.tick_params(axis="y", labelcolor=c48)
           ax48.set_ylim(y_48min, y_48max)
           ax48_data = data['plank4'][["decimal_year"]].copy()
           ax48_data["FB1"] = (data['plank4']["temp_average"] - 0.7) * 3.22
           ax48_data.to_csv("work/48_plank_FB1_out.csv", index=False, float_format="%.6f")
           if plank48 > 2:
              plot8_right_y_axe_for_T_48(ax48,0) # 
    if plot49 > 0 : # 
            #  ax49.plot(data['plank5']["decimal_year"], ((data['plank5']["temp_average"] - 0.74) * 3.22) + (data['plank4']["temp_average"]   )          
            #                         , '-', label="T plank49", color=c49, linewidth=3)
            #
            ax49 = ax1.twinx()
            ax49.plot(data['plank5']["decimal_year"], data['plank5']["FB1_plus_OLR48"] , ':', label="T plank49", color=c49, linewidth=3)
            ax49.tick_params(axis="y", labelcolor=c49)
            ax49.set_ylim(y_49min, y_49max)
            if plot49 > 2:
                plot8_right_y_axe_for_T_49(ax49,0) # 
               
    # plot52_delta_CO2_red_bars, Mauna Loa delta ,  plot_9_create_all_plots() ,   line 630
    # -----------------------------
    # part 5.2 plot52_delta_CO2_red_bars
    # 5.2.2 ΔCO₂ berechnen (per pandas) Balken
    # df52["CO2"].diff() Calculates the difference between consecutive CO₂ values
    # -----------------------------
    if plot52_delta_CO2_red_bars > 0: # 52.3    
       # 2.2.1 years 1960–2025 x_years_52_list = [1960, 1961, 1962, ..., x_frame1_max - 1]
       if x_frame1_max > 1961:
          x_years_52_list = list(range(1960, x_frame1_max+1)) # list of years 1960...
       else:
          x_years_52_list = list(range(1960, 2026)) # list of years 1960...
       # 2.2.2 Select only 2018–2025
       if x_frame1_min < 1960:
          start_of_x_index = x_years_52_list.index(1960)
       else:
          start_of_x_index = x_years_52_list.index(x_frame1_min)    
       if x_frame1_max > 2026:
          end_of_x_index = x_years_52_list.index(2026)
       elif x_frame1_max < 1960:
          end_of_x_index = 1
       else:
          end_of_x_index = x_years_52_list.index(x_frame1_max)
       x_years_52_list_subset = x_years_52_list[start_of_x_index:end_of_x_index]
       # -----------------------------
       # 2.2.3 Kurve1 CO₂ Daten https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_mlo.txt
       # https://gml.noaa.gov/ccgg/trends/mlo.html
       # https://gml.noaa.gov/ccgg/trends/global.html
       # -----------------------------
       co2_values52 = [
       316.91, 317.64, 318.45, 318.99, 319.62, 320.04, 321.38, 322.16, 323.04, 324.62, # 1960–1969
       325.68, 326.32, 327.46, 329.68, 330.19, 331.13, 332.03, 333.84, 335.41, 336.84, # 1970–1979
       338.76, 340.12, 341.48, 343.15, 344.87, 346.35, 347.61, 349.31, 351.69, 353.20, # 1980–1989
       354.45, 355.70, 356.54, 357.21, 358.96, 360.97, 362.74, 363.88, 366.84, 368.54, # 1990–1999
       369.71, 371.32, 373.45, 375.98, 377.70, 379.98, 382.09, 384.02, 385.83, 387.64, # 2000–2009
       390.10, 391.85, 394.06, 396.74, 398.81, 401.01, 404.41, 406.76, 408.72, 411.66, # 2010–2019
       414.24, # 2020
       416.41, # 2021
       418.53, # 2022
       421.08, # 2023
       424.61, # 2024
       427.35  # 2025 = 427.35  ppm
       ]
       co2_values52_subset = co2_values52[start_of_x_index:end_of_x_index]
       df52 = pd.DataFrame({  # make a DataFrame with two columns:"x_52_years" → years (x-axis) "y_52_CO2_ppm" → CO₂ values (y-axis)
            "x_52_years": x_years_52_list_subset,
            "y_52_CO2_ppm": co2_values52_subset })

       df52["Delta_CO2"] = df52["y_52_CO2_ppm"].diff().fillna(0)  
       # This line creates a new column in your DataFrame called Delta_CO2.
       ax52 = ax1.twinx()  # twinx(): Shares the same x-axis Adds a new y-axis on the right
       # growth data is different https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_gr_mlo.txt
       ax52.spines.right.set_position(("outward", 20))
       bars = ax52.bar(df52["x_52_years"], df52["Delta_CO2"], width=0.7, alpha=0.5, color=c52bar)
       plot8_right_y_axe_for_delta_ppm_increase_52(ax52, df52, 0)
       # 5.2.8 Add numbers on top of delta CO2 bars
       if plot52_delta_CO2_red_bars == 3:
          ax52.bar_label(bars, fontsize=12, fontname="Arial",padding=1, color="black")
          # end part 5.2 plot52_delta_CO2_red_bars


    # part 5.5 plot55_population_on human earth population 
    # part 5.5 plot55_population_on human earth population 
    # 5.5.1 population up to 2023 (UN WPP 2024 via OWID)
    # url = "https://ourworldindata.org/grapher/population.csv"
    # population4.csv
    # -----------------------------
        # 5.5.2 population 2023 to 2026 
    # https://www.worldometers.info/world-population/world-population-by-year/
    # 2026	8,300,678,395	0.84%	69,065,325	56
    # 2025	8,231,613,070	0.85%	69,640,498	55
    # 2024	8,161,972,572	0.87%	70,237,642	55
    # 2023	8,091,734,930	0.88%	70,327,738	54
    # 5.5.3 read csv_55_population.csv
    if plot55_population_on > 0:
       green55_text="Green line: Earth Population in billion (plot675) 55"
       df55 = pd.read_csv("read_csv/_55_population.csv")
       pop_world = (
             df55[df55["Entity"] == "World"][["Year", "Population"]]
             .query("1960 <= Year <= 2026")
             .sort_values("Year")
             .reset_index(drop=True)
          )
       # 5.5.4 in Milliarden
       pop_world["Population_Mrd"] = pop_world["Population"] / 1e9
       ax55 = ax1.twinx()
       # plot8_160_right_y_axe_55(ax55,pop_world): # 55 line 358
       plot8_160_right_y_axe_55(ax55,pop_world)    # 55.4 line 358
       # end part 5.5 plot55_population_on human earth population  


    if play_60_T_E > 0:
       if line2_play == 60:
           # Plot on the left axis (ax1) instead of creating a right axis
           ax1.plot(data['ceres_60']["decimal_year"], data['ceres_60']["T_E"], '-', 
                             label="EEI K60", color=c60, linewidth=2)
           # The left axis is already configured in plot_1_axe
       else:
         ax60 = ax1.twinx()
         ax60.plot(data['ceres_60']["decimal_year"], data['ceres_60']["T_E"], '-', 
                  label="EEI K60", color=c60, linewidth=2)
         ax60.tick_params(axis="y", labelcolor=c60)
         ax60.set_ylim(y_60min, y_60max)
         if print_debug > 9:
           print(f"plot_1242: ax60 60.8 ={play_60_T_E}")
           # and frame1 < 99:
         if (play_60_T_E > 2 and line2_play != 60) and frame1 < 99:
           plot8_right_y_axe_for_C_60( ax60 , 0 ) # 60.4 line 967


    if play_61_EEI > 0:
       ax61 = ax1 if line2_play == 61 else ax1.twinx()
       if p61_color > 0:
           eei_values = data['ceres_61']["EEI"]
           ax61.fill_between(
               data['ceres_61']["decimal_year"],
               eei_values,
               0,
               where=eei_values > 0,
               color=c65_c66,
               linewidth=0,
               interpolate=True,
               zorder=1,
           )
           ax61.fill_between(
               data['ceres_61']["decimal_year"],
               eei_values,
               0,
               where=eei_values < 0,
               color=c66_c65,
               linewidth=0,
               interpolate=True,
               zorder=1,
           )
       ax61.plot(data['ceres_61']["decimal_year"], data['ceres_61']["EEI"], '-',
                 label="EEI K61", color=c61, linewidth=2)
       if line2_play != 61:
           ax61.tick_params(axis="y", labelcolor=c61)
           ax61.set_ylim(y_61min, y_61max)
           if play_61_EEI > 0 :
              plot8_right_y_axe_for_C_61( ax61 , 0 ) # 61.9 line 957
           if print_debug > 9:
              print(f"plot1414: ax61 61.8 ={play_61_EEI}")
       
    if play_62_EEA > 0:
        ax62 = ax1.twinx()
        ax62.plot(data['ceres_62']["decimal_year"], data['ceres_62']["EEA"], '-', 
                  label="EEI K62", color=c62, linewidth=2)
        ax62.tick_params(axis="y", labelcolor=c62)
        ax62.set_ylim(y_62min, y_62max)
        if print_debug > 9:
           print(f"plot_969: ax62 62.8 ={play_62_EEA}")
        if play_62_EEA > 2:
           plot8_right_y_axe_for_C_62( ax62 , 0 ) # 62.4 line 967

    # play_63_CB    = 3 # carbon brief CO2 values https://ourworldindata.org/grapher/cumulative-co-emissions?country=~OWID_WRL&overlay=download-data
    # https://ourworldindata.org/grapher/cumulative-co-emissions?country=~OWID_WRL
    # download cumulative-co-emissions.csv displayed data and copy to 
    # work/_63a_cumulative-co-emissions.csv with columns  Entity,Code,Year,Cumulative CO₂ emissions

    if play_63_CB > 0: # 63.4
        ax63 = ax1.twinx()
        df63 = pd.read_csv("work/63a_cumulative-co-emissions_world.csv")
        if print_debug > 9:
           print(f"plot_888: ax63 63.4 ={play_63_CB}")
        world63 = (
             df63[df63["Entity"] == "World"][["Year", "Cumulative CO₂ emissions"]]
             .query("1750 <= Year <= 2026")    # .query("1750 <= Year <= 2026")
             .sort_values("Year")
             .reset_index(drop=True)
          )
        # in Gt CO2
        world63["GtCO2"] = world63["Cumulative CO₂ emissions"] / 1e9
        world63["Year63"] = world63["Year"] +0.1
        # in GtC
        world63["GtC"] = world63["Cumulative CO₂ emissions"] *12 / ( 1e9 * 44 )
        print(df63.head(3))
        print(f"plot_901: ax63 63.4 ={play_63_CB}")
        print(world63.head(3))
        world63.to_csv("work/_63b.csv", index=False, float_format='%.6f')
        # "work/_63b.csv has 5 columns Year,Cumulative CO₂ emissions, GtCO2 and GtC
        df63b = pd.read_csv("work/_63b.csv") # processed file
        print("plot_906: play_63_CB = ", play_63_CB) # 63.7 
        ax63.plot(world63["Year"], world63["GtCO2"], marker="o",  color=c63, label="play_63_CB")

        ax63.tick_params(axis="y", labelcolor=c63)
        ax63.set_ylim(y_Gmin, y_Gmax) # best scaling 2000 GtCO2
        if play_63_CB > 2:
            plot8_right_y_axe_for_C_63(ax63,0) # 63.5 line 500
    if play_64_ASR_anomaly > 0:
            ax64 = ax1.twinx()
            ax64.plot(data['ceres_64']["decimal_year"], data['ceres_64']["ASR"], '-', 
                      label="EEI K62", color=c64, linewidth=2)
            ax64.tick_params(axis="y", labelcolor=c62)
            ax64.set_ylim(y_64min, y_64max)
            if print_debug > 9:
               print(f"plot_969:  64.8 ={play_64_ASR_anomaly}")
            if play_64_ASR_anomaly > 2:
               plot8_right_y_axe_for_C_64( ax64 , 0 ) # 64.4 
    if play_65_ASR > 0:
            ax65 = ax1.twinx()
            ax65.plot(data['ceres_65']["decimal_year"], data['ceres_65']["ASR_average"], '-', 
                              label="OLR K65", color=c65, linewidth=2)
            ax65.tick_params(axis="y", labelcolor=c65)
            ax65.set_ylim(y_65min, y_65max)
            if print_debug > 9:
                print(f"plot1045: ax65 65.8 ={play_65_ASR}")
            if play_65_ASR > 2 and line2_play != 65:
                plot8_right_y_axe_for_C_65( ax65 , 0 ) # 
    if play_66_OLR > 0:
        ax66 = ax1.twinx()
        ax66.plot(data['ceres_66']["decimal_year"], data['ceres_66']["OLR48"], '-', 
                  label="OLR K66", color=c66, linewidth=2)
        ax66.tick_params(axis="y", labelcolor=c66)
        ax66.set_ylim(y_66min, y_66max)
        if print_debug > 9:
           print(f"plot_995: ax66 66.8 ={play_66_OLR}")
        if play_66_OLR > 2:
           plot8_right_y_axe_for_C_66( ax66 , 0 ) # 42.4 line 450
    # if line2_play == 65 and line3_play == 66 and play_65_ASR > 0 and play_66_OLR > 0:
    if play_65_ASR > 0 and play_66_OLR > 0:
        asr_olr = pd.merge(
           data["ceres_65"][["decimal_year", "ASR_average"]],
           data["ceres_66"][["decimal_year", "OLR48"]],
           on="decimal_year",
           how="inner",
           validate="one_to_one",
        )
        asr_above_olr = asr_olr["ASR_average"] > asr_olr["OLR48"]
        ax65.fill_between(
           asr_olr["decimal_year"],
           asr_olr["ASR_average"],
           asr_olr["OLR48"],
           where=asr_above_olr,
           color=c65_c66,
           linewidth=0,
           interpolate=True,
           zorder=1,
        )
        ax65.fill_between(
           asr_olr["decimal_year"],
           asr_olr["ASR_average"],
           asr_olr["OLR48"],
           where=~asr_above_olr,
           color=c66_c65,
           linewidth=0,
           interpolate=True,
           zorder=1,
        )
    if play_67_albedo > 0: # part 67.44
       if line2_play == 67:
           # Plot on the left axis (ax1) instead of creating a right axis
           ax1.plot(data['ceres_67']["decimal_year"], data['ceres_67']["albedo48"], '-', 
                  label="albedo K67", color=c67, linewidth=2)
           # The left axis is already configured in plot_1_axe
       else:
           ax67 = ax1.twinx()
           ax67.plot(data['ceres_67']["decimal_year"], data['ceres_67']["albedo48"], '-', 
                  label="albedo K67", color=c67, linewidth=2)
           ax67.tick_params(axis="y", labelcolor=c67)
           ax67.set_ylim(y_67min, y_67max)
           if print_debug > 9:
              print(f"plot1012: ax67 67.48 ={play_67_albedo}")
           if play_67_albedo > 2:
              plot8_right_y_axe_for_C_67( ax67 , 0 ) # part

    if play68_ERA > 0: # 67.44 plotting.py line 1044 plot era_68 data
        if line2_play == 68:
           # Plot on the left axis (ax1) instead of creating a right axis
           ax1.plot(data['era_68']["decimal_year"], data['era_68']["T_average"], '-', 
                             label="era5 temperature K68", color=c68, linewidth=3)
           # The left axis is already configured in plot_1_axe
        else:
           ax68 = ax1.twinx()
           if play68_ERA < 15:  
              if x_frame1_max - x_frame1_min < 8: lw=0.8
              else: lw=0.4
           elif play68_ERA < 50:  lw=0.4
           else:  lw=4
           ax68.plot(data['era_68']["decimal_year"], data['era_68']["T_average"], '-', 
                  label="era5 temperature K68", color=c68, linewidth=lw)
           ax68.tick_params(axis="y", labelcolor=c68)
           ax68.set_ylim(y_68min, y_68max)
           if print_debug > 19:
              print(f"plot_1482: ax68 68.48 ={play68_ERA}")
           if play68_ERA > 2:
              plot8_right_y_axe_for_C_68( ax68 , 0 ) # part
    if play69_AA > 0:            # 69.61
        ax69 = ax1.twinx()       # 69.62  plotting.py 1259 make axis ax 69
        ax69.plot(data['ceres_69']["decimal_year"], data['ceres_69']["AA12"], '-',   # 69.63 
                  label="EEI K69", color=c69, linewidth=2)
        ax69.tick_params(axis="y", labelcolor=c69) # 69.65
        ax69.set_ylim(y_69min, y_69max)            # 69.69 scale the plot field
        if print_debug > 9:
           print(f"plot1265:  69.70 ={play69_AA}")
        if play69_AA > 2:
           plot8_right_y_axe_for_C_69( ax69 , 0 ) # call   # 69.72 call  plotting.py 562

    if plot71_temperature > 0 : # 71.41
        # 71.42 years scale x axis
        years71 = np.arange(x_frame1_min, x_frame1_max + 1 )
        # 71.43 see models.px line 500
        T_71values = T_71_rees(years71)
        # 71.46 Create DataFrame for convenience
        df71 = pd.DataFrame({
              "Year71": years71,
              "Modeled71": T_71values })
        # 71.47 case line 2 use the left y axis (ax1) instead of creating a right axis
        if plot71_temperature == 2:
           ax1.plot(df71["Year71"], df71["Modeled71"], '--', label="T formula CO2=  K6", color=c71, linewidth=3)
           # The left y-axis is already configured in plot_1_axe
        else:
           ax71 = ax1.twinx()
           # 71.50 plot
           ax71.plot(df71["Year71"], df71["Modeled71"], '--', label="T formula CO2=  K6", color=c71, linewidth=3)
           ax71.tick_params(axis="y", labelcolor=c71)
           ax71.set_ylim(y_71min, y_71max) #  # 71.54 scale
           # 71.56 call plotting.px line 520
           if plot71_temperature > 2:
              plot8_right_y_axe_for_T_71(ax71,0)
        # end  # 71.77

    if plot72_AESS_T > 0 : # 72.4
        # 72.42 years scale x axis
        years72 = np.arange(x_frame1_min, x_frame1_max + 1 )
                  # old local define T_72values = T_model72(years72)
        # 72.44 call define T_72: from models.py line 540         
        T_72values = T_72(years72)
        # 72.50 copy data to data frame df72 Create DataFrame for convenience
        df72 = pd.DataFrame({
               "Year72":      years72,
               "Modeled72": T_72values })
        # 71.57 case line 2 use the left y axis (ax1) instead of creating a right axis
        if plot72_AESS_T == 2:
           ax1.plot(df72["Year72"], df72["Modeled72"], '--', label="T formula CO2=  K6", color=c72, linewidth=3)
           # The left y-axis is already configured in plot_1_axe
        else:
           ax72 = ax1.twinx()  # twinx(): Shares the same x-axis Adds a new y-axis on the right
           ax72.plot(df72["Year72"], df72["Modeled72"], '--', label="T formula CO2=  K72", color=c72, linewidth=3)
           ax72.tick_params(axis="y", labelcolor=c72)
           
           ax72.set_ylim(y_72min, y_72max) #  # 72.64 scale
           # 72.66 call plotting.px line 520
           if plot72_AESS_T > 2:
              plot8_right_y_axe_for_T_72(ax72,0)
        # end  # 72.77

    if plot73_ECS_T > 0 : # 73.40
        # plot73_ECS_T Earth Climate sensitivity 
        # 7.3  dT=ECS*log2(C/C0) # T560ppm=ECS*log2(560/280) 
        # 73.41 years scale x axis
        years73 = np.arange(x_frame1_min, x_frame1_max + 1 )
        # 73.44 call define T_72: from models.py line 570     
        T_73values = T_73(years73)
        # 73.4 Create DataFrame for convenience
        df73 = pd.DataFrame({
               "Year73": years73,
               "Modeled73": T_73values })
        # 7.3.6 plot_ax73_temperature
        ax73 = ax1.twinx()  # twinx(): Shares the same x-axis Adds a new y-axis on the right
        ax73.plot(df73["Year73"], df73["Modeled73"], '--', label="T formula CO2=  K73", color=c73, linewidth=3)
        ax73.tick_params(axis="y", labelcolor=c73)
        ax73.set_ylim(y_73min, y_73max) #  # 73.64 scale
        # 72.66 call plotting.px line 520
        if plot73_ECS_T > 2:
            plot8_right_y_axe_for_T_73(ax73,0)
       
    # plot74_GIS_T,   GIS temperature  ,  plot_9_create_all_plots() ,   line 1040
    if plot74_GIS_T > 0 : # 74.14 plot the GIS data plotting.py line 1567
        if plot74_GIS_T == 2:
           # Plot on the left axis (ax1) instead of creating a right axis
           #ax1.plot(data['Global Mean']["Year"], data['Global Mean']["Global Mean"]+0.3, '-', 
           ax1.plot(data['Global Mean']["Year"], data['Global Mean']["Global Mean"], '-', 
                  label="T GIS K74", color=c74, linewidth=3)
           # The left axis is already configured in plot_1_axe
        else:
           ax74 = ax1.twinx()
           ax74.plot(data['Global Mean']["Year"], data['Global Mean']["Global Mean"], '-', 
                  label="T GIS K74", color=c74, linewidth=3)
           ax74.tick_params(axis="y", labelcolor=c74)
           ax74.set_ylim(y_74min, y_74max)
           if plot74_GIS_T > 2:
              plot8_right_y_axe_for_T_74(ax74,0) # 74.5 line 500

    # part 75 plot 2015 .41°C linear fit
    # linear_41_75  = 4 # part 75    Hansen 2015 .41°C linear fit
    # https://www.columbia.edu/~jeh1/mailings/2026/ElNino.2026.02.06.pdf
    # 7.5.2 Year75,Global Mean
    if linear_41_75 > 0:
       df75 = pd.read_csv("temp/75_Hansen_increase_41C.csv",  comment="#")
       if plot74_GIS_T == 2:
          ax1.plot(data['Hansen_75']["Year75"], data['Hansen_75']["temp"], ':' ,label="T75", color=c75, linewidth=3)
       else: 
          ax75 = ax1.twinx()  # twinx(): Shares the same x-axis Adds a new y-axis on the right
          ax75.plot(data['Hansen_75']["Year75"], data['Hansen_75']["temp"], ':', 
                         label="T K75", color=c75, linewidth=2)
          ax75.tick_params(axis="y", labelcolor=c75)
          ax75.set_ylim(y_75min, y_75max) # scale
          if linear_41_75 > 222:
             plot8_right_y_axe_for_T_75(ax75,0) # 75.5 line 530
          # end 7.5

    if plot76_my_T > 0:
       # 76.2 years scale x axis
       years76 = np.arange(x_frame1_min, x_frame1_max + 1 )
       T_76values = T_76(years76)
       #print(T_76values)
       # 76.3. Create DataFrame for convenience
       df76 = pd.DataFrame({
             "Year76":      years76,
             "Modeled76": T_76values })
       # 76.4 plot76_temperature
       ax76 = ax1.twinx()  # twinx(): Shares the same x-axis Adds a new y-axis on the right
       ax76.plot(df76["Year76"], df76["Modeled76"], '--', label="T formula CO2=  K76", color=c76, linewidth=3)
       ax76.tick_params(axis="y", labelcolor=c76)
       ax76.set_ylim(y_76min, y_76max) # scale
       if print_debug > 9:
            print(f"plot1617: ax76 ={plot76_my_T} {'='*2}")
       if plot76_my_T > 2:
            plot8_right_y_axe_for_T_76(ax76,0) # 76.5 line 540
       # end 7.6 plot76_my_T

    if plot_T_77 > 0:
       # 77.2 years scale x axis
       years77 = np.arange(x_frame1_min, x_frame1_max + 1 )
       T_77values = T_77(years77)
       #print(T_77values)
       # 7.6.3. Create DataFrame for convenience
       df77 = pd.DataFrame({
             "Year77":      years77,
             "Modeled77": T_77values })
       ax77 = ax1.twinx()  # twinx(): Shares the same x-axis Adds a new y-axis on the right
       ax77.plot(df77["Year77"], df77["Modeled77"], '--', label="T formula CO2=  K77", color=c77, linewidth=3)
       ax77.tick_params(axis="y", labelcolor=c77)
       ax77.set_ylim(y_77min, y_77max) # scale
       if print_debug > 9:
            print(f"plot1143: no need for second T axis on the right ax77 ={plot_T_77} {'='*2}")
       if plot_T_77 > 2:
            plot8_right_y_axe_for_T_77(ax77,0) # 77.5 line 540
       # end 77.66 plot_T_77

    if plot_T_78 > 0:
       # 78.2 years scale x axis
       years78 = np.arange(x_frame1_min, x_frame1_max + 1 )
       T_78values = T_78(years78)
       #print(T_78values)
       # 7.6.3. Create DataFrame for convenience
       df78 = pd.DataFrame({
             "Year78":      years78,
             "Modeled78": T_78values })
       ax78 = ax1.twinx()  # twinx(): Shares the same x-axis Adds a new y-axis on the right
       ax78.plot(df78["Year78"], df78["Modeled78"], '--', label="T formula CO2=  K78", color=c78, linewidth=3)
       ax78.tick_params(axis="y", labelcolor=c78)
       ax78.set_ylim(y_78min, y_78max) # scale
       if print_debug > 9:
            print(f"plot1654: no need for second T axis on the right ax78 ={plot_T_78} {'='*2}")
       if plot_T_78 > 2 and frame1 < 99:
            plot8_right_y_axe_for_T_78(ax78,0) # 78.5 line 540
       # end 78.66 plot_T_78

    if era365_79 > 0: # 79.44 plotting.py line 1044 plot era_79 data
        if line2_play == 79:
           # Plot on the left axis (ax1) instead of creating a right axis
           ax1.plot(data['era_79']["decimal_year"], data['era_79']["T_average"], '-', 
                             label="era5 temperature K79", color=c79, linewidth=2)
           # The left axis is already configured in plot_1_axe
        else:
           ax79 = ax1.twinx()
           if era365_79 < 15:  lw=1.5
           elif era365_79 < 50:  lw=0.4
           else:  lw=2
           ax79.plot(data['era_79']["decimal_year"], data['era_79']["T_average"], '-', 
                  label="era5 temperature K79", color=c79, linewidth=lw)
           ax79.tick_params(axis="y", labelcolor=c79)
           ax79.set_ylim(y_79min, y_79max)
           if print_debug > 19:
              print(f"plot_1482: ax79 79.48 ={era365_79}")
           if era365_79 > 2:
              plot8_right_y_axe_for_C_79( ax79 , 0 ) # part




    # end plot_9_create_all_plots(ax1, data):
