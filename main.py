# main.py
v = "5S40" #  frame2,3,5,7,8 print frame number on left upper corner
# main():  line 55
# main_frame1():        # make frame1 only               line 98
# main_frame1_data():                                    line 192 
# main_save_csv( output_data , dir1 , filename ):        line 333
# main_save_file( fig , dir1 , filename ):               line 356
# https://github.com/Boettcher1960/5_CO2_EEI_T
#
# ocean stratification https://bsky.app/profile/thomas-boettcher.bsky.social/post/3mj7zx7fzsc26
# https://drtomharris.substack.com/p/the-great-decoupling-how-ocean-stratification
# http://www.ocean.iap.ac.cn/ftp/images_files/Stratification_global_time_series.txt
# 
# https://gml.noaa.gov/aggi/aggi.html
# https://www.nature.com/articles/s43247-026-03427-w#
# https://bsky.app/profile/thomas-boettcher.bsky.social/post/3miz5mmll3k2z
#
# andrew dessler python for perciptation
#    https://github.com/aedessler/precipitable-water
#
# copernicus tool
#  https://github.com/Boettcher1960/5_CO2_EEI_T/

import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator, StrMethodFormatter
import pandas as pd
import numpy as np
import os
import sys

# Import modules
from temp import *
from config import *
from data_processing import *
from models import *
from plotting import *
from text import *
from Rovang import *
from ceres import *
import config as config_module
import data_processing as data_processing_module
import models as models_module
import plotting as plotting_module
import text as text_module
import ceres as ceres_module

if print_debug > 19:
   print("")
   print("main_051: start main ", line2_play , line3_play , line4_play)
   

####################################################################
# main():  line 55
####################################################################
def main():
    """Main execution function"""
    global frame1

    # process 5 figure ibn one run:  figure102....figure110 
    if run_10_frames > 10:
        for figure_id in (102, 103, 105, 106, 110):
            apply_frame1_settings(figure_id)
            main_frame1()
    elif run_10_frames  == 3:
        figure_id = 103
        apply_frame1_settings(figure_id)
        main_frame1()
    elif run_10_frames  == 5:
        figure_id = 105
        apply_frame1_settings(figure_id)
        main_frame1()
    elif run_10_frames  == 6:
        figure_id = 106
        apply_frame1_settings(figure_id)
        main_frame1()

    if frame1 > 0:    # one figure 100
        main_frame1()
    if frame2  > 0:    # one figure 200
        temp_era5_frame2()
    if frame3 == 3:   # one figure 300
        frame3_log()
    elif frame3 == 4: # one figure 300
        frame3_lin()
    if frame4 > 1:    # one figure 400
        ceres_eei_frame4()
    if frame5 > 1:    # one figure 5 era5 temperature
        temp_era5_frame5()
    if frame6 > 0:   # one figure 504 ERA5 trailing 365-day temperature
        temp_500_days_frame6()
    if frame7 > 0:   # compare ERA5 daily temperatures in 2024 and 2026
        temp_era5_frame7()
    if frame8 > 0:   # 365-day ERA5 mean with SON seasonal means
        from hansen import hansen_era5_frame8

        hansen_era5_frame8()
# end main():



####################################################################
# main_frame1():        # make frame1 only  line 98
####################################################################
def main_frame1():  # make one figure only
    """Main execution function"""
    global frame1
    
    # Create header parameter string
    header_parameter = (f" "
                       f"2({plot22_CO2_Mauna_Loa}{plot23_Glen_CO2}{plot25_long_CO2}" 
                       f" 3({plot31_CO2_emission}{plot34_CO2_emission} 4({plot42_EEI_48month}"
                       f"{plot43_eei_12month}{plot45_OLR}{plot46_ASR}{plot47_albedo48}_{plank48}{plot49} 5({plot52_delta_CO2_red_bars}"
                       f"{plot53_CO2_orange2025}{plot54_Glen_delta_on}{plot55_population_on}"
                       f" 6({play_61_EEI}{play_62_EEA}{play_63_CB}_{play_64_ASR_anomaly}{play_65_ASR}{play_66_OLR}_{play_67_albedo}{play68_ERA}{play69_AA}"
                       f" 7({plot71_temperature}{plot72_AESS_T}{plot73_ECS_T}{plot74_GIS_T}"
                       f"{linear_41_75}{plot76_my_T}")
    
    if print_debug > 9:
       print("main_199: start figure_1 =", frame1)

    # Process CERES data
    ceres_process_data()
    
    # Setup figure
    fig, ax1 = setup_figure(scale_mode)
    
    # Load data
    data = main_frame1_data()
    
    # 8.3 print the left y axis  # Configure axes plotting.py 
    ax1 = plot_1_axe(ax1)
    
    # call plotting.py line 200 to line 500
    plot_9_create_all_plots(ax1, data)
    
    # Add grid lines
    add_grid_lines(ax1)
    
    # Add vertical bands
    add_vertical_bands(ax1, C280)

    if plot8_hansen_seasons == 3:
        from hansen import plot_hansen_seasonal_means
        plot_hansen_seasonal_means(ax1, season_mode=frame8_seasons)
    elif plot8_hansen_seasons == 4:
        from hansen import plot_hansen_seasonal_means
        plot_hansen_seasonal_means(ax1, season_mode=frame8_seasons)

    if plot8_hansen_seasons in (3, 4) and frame8_seasons in (2, 4):
        el_nino_color = "hotpink"
        ax1.annotate(
            "",
            xy=(2016.2, 1.540),
            xytext=(2015.8, 1.217),
            arrowprops={
                "arrowstyle": "->",
                "color": el_nino_color,
                "lw": 3,
                "mutation_scale": 20,
            },
            zorder=10,
        )
        ax1.annotate(
            "2015 El Ninio 0.3°C jump 1.22°C to 1.54°C",
            xy=(2016.2, 1.540),
            xycoords="data",
            xytext=(0.03, 0.6),
            textcoords="axes fraction",
            ha="left",
            va="center",
            fontsize=12,
            color=el_nino_color,
            bbox={
                "boxstyle": "round,pad=0.4",
                "facecolor": "white",
                "edgecolor": el_nino_color,
                "alpha": 0.95,
            },
            arrowprops={
                "arrowstyle": "->",
                "color": el_nino_color,
                "lw": 2,
            },
            zorder=15,
        )
        ax1.set_xlim(right=max(x_frame1_max, 2027.2))
        ax1.annotate(
            "",
            xy=(2027.2, 2.2),
            xytext=(2026.8, 1.8),
            arrowprops={
                "arrowstyle": "->",
                "color": "red",
                "lw": 5,
                "mutation_scale": 30,
            },
            zorder=10,
        )
        ax1.annotate(
            "2027 El Ninio jump 1.8°C to 2.2°C",
            xy=(2027.2, 2.18),
            xycoords="data",
            xytext=(0.4, 0.93),
            textcoords="axes fraction",
            ha="left",
            va="center",
            fontsize=14,
            color="red",
            bbox={
                "boxstyle": "round,pad=0.4",
                "facecolor": "white",
                "edgecolor": "red",
                "alpha": 0.95,
            },
            arrowprops={"arrowstyle": "->", "color": "red", "lw": 2},
            zorder=15,
        )


    
    # Add temperature band if temperature plots are active # 74.9
    if plot71_temperature > 0 or plot72_AESS_T > 0 or plot73_ECS_T > 0 or plot74_GIS_T > 0:
        add_temperature_band(ax1) # 1.5 to 2 on left y axis
        # Find the active temperature axis
        for ax in [ax1] + ax1.get_figure().get_axes():
            if hasattr(ax, 'get_ylabel') and 'Temperature' in ax.get_ylabel():
                add_temperature_band(ax)
                # print(f"main_378{'='*1} temperature_band")
                break
    
    # Add text annotations
    text_9_print_7_lines(fig, ax1, header_parameter)
    
    # Add x-axis label
    ax1.set_xlabel("year", fontsize=20)
    ax1.xaxis.set_major_locator(MaxNLocator(nbins=10, integer=True))
    ax1.xaxis.set_major_formatter(StrMethodFormatter("{x:.0f}"))
    plt.xticks(fontsize=20)
    ax1.tick_params(axis="x", labelcolor="black", labelsize=20)
    
    axes = plt.gcf().get_axes()
    # Keep axes 0, 1, 2, hide all others
    # print("main_468: call plot_6_remove_axe1.")
    #plot_6_remove_axe1(axes,yr_delete)
    plot_6_remove_axe1(axes,-1) # -1= no delete, print only
    #plot_6_remove_axe1(axes,0) # delete axe 
    # plot_6_remove_axe1(axes,1) # delete axe 
    #plot_6_remove_axe1(axes,2) # delete axe 
    #plot_6_remove_axe1(axes,3) # delete axe 
    #plot_6_remove_axe1(axes,4) # delete axe 
    #plot_6_remove_axe1(axes,5) # delete axe 5, not axe 0
    #plot_6_remove_axe1(axes,6)  # delete axe 6
    
    # Adjust layout
    fig.tight_layout()
    plt.tight_layout()
    
    # Show plot
    plt.show()
    
    # Save plot
    if frame_save > 2:
       dir1 = f"temp/" # dir1 = save_dir # = f"temp/"  
       filename = "frame1.png"
       main_save_file( fig, dir1 , filename )

    save_png1(fig)

    save_png5(fig)

    # Close figure
    plt.close(fig)

# end main_frame1()    make frame1 only



####################################################################
# main_frame1_data():     line 192 
####################################################################
def main_frame1_data():
    data = {}
    # Load CO2 data if needed
    if plot22_CO2_Mauna_Loa > 0:  # 22.3 load the mauna loa CO2 data
        data['co2'] = load_co2_mauna_loa(x_frame1_min, x_frame1_max)
        if print_debug > 19:
           print(f"main_168: plot22_CO2_Mauna_Loa 22.3 ={plot22_CO2_Mauna_Loa}")
           print(f"main_169: Last 3 CO2 rows: {data['co2'][-3:] if len(data['co2']) >= 3 else data['co2']}")     
    if plot28_E_T > 0: # 28.9 read
        # data['ceres_28'] = pd.read_csv("work/28g_T_E.csv") august 2026 data
        data['ceres_28'] = pd.read_csv("work/28g_T_E.csv")
        if print_debug > 9:
           print(f"main__56: 28.69 read ={plot28_E_T}")  
    if plot29_ETq > 0: # 29.9 read
        # data['ceres_62'] = pd.read_csv("work/29g_T_E.csv")
        data['ceres_29'] = pd.read_csv("work/29g_T_E.csv")
        if print_debug > 9:
            print(f"main__62: 29.69 read ={plot29_ETq}")  
    if plot30_c > 0: # 30.9 read
        # data['ceres_62'] = pd.read_csv("work/30g_T_E.csv")
        data['ceres_30'] = pd.read_csv("work/30g_T_E.csv")
        if print_debug > 9:
            print(f"main__62: 30.69 read ={plot30_c}")  
    if plot42_EEI_48month > 0: # _plot_42_41g50.csv"
        data['ceres_42'] = pd.read_csv("ceres/42_EEI48month_2026.csv")
        # data['ceres_42'] = pd.read_csv("read_csv/_42_EEI48month_2026_08.csv")
    if plot43_eei_12month > 0: # 43.2 data['ceres_43'] = pd.read_csv("read_csv/_43_EEI12month_2026_08.csv")
        data['ceres_43'] = pd.read_csv("ceres/43_EEI12month_2026.csv")
        if print_debug > 19:
           print(f"main_176: 43.2 read ={plot43_eei_12month}")
           #data['ceres_43'] = pd.read_csv("csv/csv44/_plot_41_41g12.csv")
    if part44_ceres_eei > 0:
        if print_debug > 19:
           print(f"main_180: custom-read 44.7 ={part44_ceres_eei}")
        data['ceres_custom'] = pd.read_csv("ceres/43_EEI12month_2026.csv")
    if plot45_OLR > 0: # Outgoing Longwave Radiation OLR
        data['ceres_45'] = pd.read_csv("ceres/45_OLR_48month_2026.csv")
        if print_debug > 9:
           print(f"main__92: OLR read 45.1 ={plot45_OLR}")
    if plot46_ASR > 0: # Outgoing Longwave Radiation OLR
        data['ceres_46'] = pd.read_csv("ceres/46_ASR_48month_2026.csv")
        if print_debug > 9:
           print(f"main_302: ASR read 46.1 ={plot46_ASR}")
    if plot47_albedo48 > 0: # _64c_ASR.csv read_csv/_47_ASR_12month_2026_02.csv
        data['ceres_47'] = pd.read_csv("ceres/47_albedo_48_month.csv")
        if print_debug > 9:
           print(f"main_316: 47.2 read ={plot47_albedo48}")
    # Load 
    if plank48 > 0: #  pd.read_csv("work/_48_era5_in.csv")  _48monthly_era5_in.csv 
        data['plank4'] = pd.read_csv("work/_48monthly_era5_in.csv")
    if plot49 > 0: #  pd.read_csv("work/_48_era5_in.csv")
        create49_fb1_olr48_sum(
          "work/_49_in_plank_FB1.csv", # plank FB1 in 
          "work/_49_OLR_48month_2026_08.csv", # outgoing longwave radiation OLR
          "work/_49_FB1_plus_OLR48.csv", # 
         )
        data['plank5'] = pd.read_csv("work/_49_FB1_plus_OLR48.csv")
    # part 5.2 plot52_delta_CO2_red_bars
    # part 5.3 plot53_CO2_orange2025
    # part 5.4 plot54_Glen_delta_on
    # part 5.5 plot55_population_on human earth population 
    # -----------------------------
    # part 5.2 plot52_delta_CO2_red_bars
    # 5.2.2 ΔCO₂ berechnen (per pandas) Balken
    # df52["CO2"].diff() Calculates the difference between consecutive CO₂ values
    # -----------------------------
    if plot52_delta_CO2_red_bars > 0: # 52.3
        if print_debug > 9:
           print(f"main_262: plot52_delta_CO2_red_bars # 52.3 ={plot52_delta_CO2_red_bars}")

    if play_60_T_E > 0: # 60.9 read
        # data['ceres_62'] = pd.read_csv("work/62c_EEA.csv")
        data['ceres_60'] = pd.read_csv("work/60g_T_E.csv")
        if print_debug > 9:
           print(f"main_410: 60.69 read ={play_60_T_E}")  
    if play_61_EEI > 0: # 61.9 read
        data['ceres_61'] = pd.read_csv("ceres/-61c_out_EEI.csv")
        if print_debug > 9:
           print(f"main_289: 61.9 read ={play_61_EEI}")
    if play_62_EEA > 0: # 62.9 read
        # data['ceres_62'] = pd.read_csv("work/62c_EEA.csv")
        data['ceres_62'] = pd.read_csv("work/62g_EEA.csv")
        if print_debug > 9:
           print(f"main_383: 62.69 read ={play_62_EEA}")    
    if play_64_ASR_anomaly > 0: # 62.9 read
        data['ceres_64'] = pd.read_csv("read_csv/_64c_ASR.csv")
        # data['ceres_64'] = pd.read_csv("work/c62d_ceres.csv")
        if print_debug > 9:
           print(f"main_362: 64.9 read ={play_64_ASR_anomaly}") 
    if play_65_ASR > 0: # 
        data['ceres_65'] = pd.read_csv("work/_CERES_65_ASR.csv")
        if print_debug > 9:
           print(f"main_355: 65.9 read ={play_65_ASR}")  
    if play_66_OLR > 0: # 66.9 read 'ceres/-66c_OLR.csv'
        data['ceres_66'] = pd.read_csv("ceres/-66c_OLR.csv")
        if print_debug > 9:
           print(f"main_357: 66.9 read ={play_66_OLR}")  
    if play_67_albedo > 0: # 67.49 read 
        data['ceres_67'] = pd.read_csv("ceres/67_CERES_albedo.csv")
        if print_debug > 9:
           print(f"main_311: 67.49 read ={play_67_albedo}")  
    if play68_ERA > 0: # 68.39 main.py line 377 read  work/_68_out.csv into  'era_68'
        # 68.12 the main.py part line 266     
        if print_debug > 9:
           print(f"main_300:  68.13 play68_ERA={play68_ERA}")
        # part 68.13 set some variables
        window_months=play68_ERA
        if play68_ERA > 11:
           min1_periods=12
        else:
           min1_periods=play68_ERA
        use_center=False
        column_read    ='ano_91-20'
        column_average ='T_average'
        # part 68.15  call data_processing_create68_running_average for global era5 temperatue)
        # df68c = data_processing_create68_running_average( 'temp/era5.csv', 
        df68c = data_processing_create68_running_average( 'temp/era5.csv', 
                                         'work/_68_out.csv',
                                          column_read,             #  column_name='ano_91-20')
                                          column_average,          #  column_name='T_average')
                                            window_months=play68_ERA,
                                            min_periods=min1_periods,
                                            center=use_center)

        data['era_68'] = pd.read_csv("work/_68_out.csv")
        if print_debug > 19:
           print(f"main_298: 68.41 read ={play68_ERA}")  

    if play69_AA > 0: # 69.55 read
        data['ceres_69'] = pd.read_csv("work/69c_AA.csv") # 69.56 read into data field
        if print_debug > 9:
           print(f"main_386: 64.57 read 69c_AA.csv  play69_AA ={play69_AA}") 
    # Load GIS temperature data
    if plot74_GIS_T > 0: # 74.33 models.py line 955 df = pd.read_csv("temp/74_GISS_2026_04.csv", comment="#")
        data['Global Mean'] = pd.read_csv("temp/74_GISS_temp.csv", 
                                        comment="#",  # na_values="*")
                                        na_values=["*", "-999", "999.9", ""])
    if linear_41_75 > 0: # 75.55 read df75 = pd.read_csv("read_csv/_75_hansen_41C.csv") # our world in data file
        data['Hansen_75'] = pd.read_csv("temp/75_Hansen_increase_41C.csv",  comment="#")
    if era365_79 > 0: # 79.39 main.py line 377 read  work/_68_out.csv into  'era_68'
        # 68.12 the main.py part line 266     
        if print_debug > 9:
           print(f"main_338:  79.13 era365_79={era365_79}")
        # part 79.13 set some variables
        window_months=era365_79
        if era365_79 > 11:
           min1_periods=12
        else:
           min1_periods=era365_79
        use_center=False
        column_read    ='ano_91-20'
        column_average ='T_average'
        # part 79.15  call data_processing_create68_running_average for global era5 temperatue)
        # df68c = data_processing_create68_running_average( 'temp/era5.csv', 
        df68c = data_processing_create68_running_average( 'temp/era5.csv', 
                                         'work/_79_out.csv',
                                          column_read,             #  column_name='ano_91-20')
                                          column_average,          #  column_name='T_average')
                                            window_months=era365_79,
                                            min_periods=min1_periods,
                                            center=use_center)

        data['era_79'] = pd.read_csv("work/_79_out.csv")
        if print_debug > 19:
           print(f"main_360: 79.41 read ={era365_79}")  




    return data
    # end main_frame1_data():



####################################################################
# 
####################################################################
def hide_other_right_axes(ax1, keep_axis):
    """Hide all right y-axes except the one we want to keep"""
    # Get all axes in the figure
    all_axes = ax1.get_figure().get_axes()
    for ax in all_axes:
        if ax != ax1 and ax != keep_axis:
            # Check if this is a right y-axis (has a spine on the right)
            if ax.spines['right'].get_visible():
                ax.spines["right"].set_visible(False)
                ax.tick_params(right=False, labelright=False)



####################################################################
# main_save_csv( output_data , dir1 , filename ): line 333
####################################################################
# frame_save =  0=no save 4=save png desktop   5=save csv  20 save all
#                          14=save png in temp  15=save csv  20 save all
# save_root = f"/Users/thomasboettcher/Desktop/save"  
# filename = "ERA5.csv"
# dir1     = save_dir # = f"temp/" 
# filename = "ERA5.csv"
#####################################################################
def main_save_csv( output_data , dir1 , filename ):
    #                               save_root = f"/Users/thomasboettcher/Desktop/save" 
    if frame_save > 4: # save csv to desktop
        output_csv = save_root + dir1 + filename
        output_data.to_csv(output_csv, index=False, float_format="%.6f")
    if frame_save > 14: # save csv to Dokumente python 
        output_csv =  dir1 + filename
        output_data.to_csv(output_csv, index=False, float_format="%.6f")
    if print_debug > 9:
       print(f"main_351: save csv  {save_root} to {dir1}  {filename}   main_save_csv "  )



####################################################################
# main_save_file( fig , dir1 , filename ): line 356
####################################################################
# frame_save =  0=no save 4=save png desktop   5=save csv  20 save all
#                          14=save png in temp  15=save csv  20 save all
# save_root = f"/Users/thomasboettcher/Desktop/save"  
# save_dir  = f"temp/"    dir1 = "temp/"
# filename  = "figure4_era5_temp_last_365_days.png"
#####################################################################
def main_save_file( fig , dir1 , filename ):
    #                               save_root = f"/Users/thomasboettcher/Desktop/save" 
    if frame_save > 3:
        output_path = save_root + dir1 + filename
        fig.savefig(output_path, dpi=300, bbox_inches="tight")
    #
    if frame_save > 13:
       output_path = dir1 + filename
       fig.savefig(output_path, dpi=300, bbox_inches="tight")
    # 
    if print_debug > 19:
        print(f"main_429: {frame_save}save  {save_root} to {dir1}  {filename}   main_save_file "  )




####################################################################
# 0=no save 4=save png desktop    5=save csv  12 = figure{frame1}_EEI_T.png
# frame_save =  12 = figure{frame1}_EEI_T.png
def save_png1(fig):
    output_dir = os.path.join(os.path.dirname(__file__), "png")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, f"figure{frame1}_EEI_T.png")
    if frame_save > 11: # 12 = figure{frame1}_EEI_T.png
       fig.savefig(path, dpi=300, bbox_inches="tight")
       if print_debug > 9:
          print(f"main_411: saved figure {frame1} to {path}")


####################################################################
# save_png5(fig):  /Users/thomasboettcher/Desktop/figure_5_EEI.png
def save_png5(fig):
    filename = "figure_5_EEI"
    path2 = f"/Users/thomasboettcher/Desktop/{filename}"
    if frame_save > 3: # save figure_5_EEI.png to desktop
       fig.savefig(path2, dpi=300, bbox_inches="tight")
       if print_debug > 19:
          print(f"main_401: saved figure_5 to desktop {path2}")


####################################################################
# 
def apply_frame1_settings(figure_id):
    """Apply one Figure 100 configuration to every module that consumes it."""
    settings = config_module.apply_frame1_settings(figure_id)
    globals().update(settings)
    for module in (
        data_processing_module,
        models_module,
        plotting_module,
        text_module,
        ceres_module,
    ):
        vars(module).update(settings)


    


if __name__ == "__main__":
    if "--visualize-era5-temp-average" in sys.argv[1:]:
        temp_era5_frame2() # in ceres.py line 420
    else:
        main()
