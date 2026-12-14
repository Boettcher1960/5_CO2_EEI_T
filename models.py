# models.py
# version 5K10
# includes the documentation
import numpy as np
import pandas as pd
from config import *
from config import *
#import config

C280 = 280

def T_model76(t):
    """My best temperature model"""
    x = t - 2000
    return 0.00034 * x**2 + 0.0238 * x + 0.74


#########################################################
# plot22_CO2_Mauna_Loa  ##############################
#########################################################
# https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_mlo.txt
#                           2023   421.08     0.12
#                           2024   424.61     0.12    add+3.53
#                           2025   427.35     0.12    add+2.74
#                           https://gml.noaa.gov/ccgg/trends/mlo.html
#                           https://gml.noaa.gov/ccgg/trends/global.html
#                           part 2.3 plot23_Glen_CO2 
# 2026.10.15 plots using plot22_CO2_Mauna_Loa = 2
#
# part 2.5 plot25_long_CO2  -800 000 years ppm CO2 file



#########################################################
# plot23_Glen_CO2  ##############################
#########################################################
# CO2 concentration in ppm   CO2= 0.0132t² - 51t + 49,536   (CO2 emission linear)  23
#  plot23_Glen_CO2 = 0.013t² - 51t + 49,536 in dark blue 
#  source a plot with the formula explained in a thread
#  source https://x.com/Gergyl/status/1810632238230589564
# 2026.10.15 plots using plot23_Glen_CO2 = 2 
# 2026.10.15 plots using plot23_Glen_CO2 = 3 




# plot24 ist frei

#########################################################
# plot25_long_CO2  ##############################
#########################################################
# plot25_long_CO2 = 2      # 2, 3 25.1 
#  part 2.5 plot25_long_CO2  -800 000 years ppm CO2 file
# 2026.10.15 plots using plot25_long_CO2 = 2
# 2026.10.15 plots using plot25_long_CO2 = 3



#########################################################
# 27    play_60_EEI_T = 12   ############################
#########################################################
# plot27_EsT = 0 #  EEI simulates EEI linear  every 1 W/m²/month 
# 5M60 run 2000 48month
# frame4 quadratic fit: EEI = 0.001172890(year - 2000)^2 +0.009681549(year - 2000) +0.437438919 W/m²; R² = 0.960527
# frame4 linear fit: EEI = 0.041051726(year - 2000) +0.296319164 W/m²; R² = 0.925173
# 2050 3.859032797  2.350615930
# 5M61 run 2005 48month
# frame4 quadratic fit: EEI = 0.000859832(year - 2005)^2 +0.029327812(year - 2005) +0.474645167 W/m²; R² = 0.959348
# frame4 linear fit: EEI = 0.047882325(year - 2005) +0.408183537 W/m²; R² = 0.949764
# 2050 3.540003616   2.564883279
# 5M62 run 2015 48month
# frame4 quadratic fit: EEI = -0.000087244(year - 2015)^2 +0.056552005(year - 2015) +0.842952582 W/m²; R² = 0.942451
# frame4 linear fit: EEI = 0.055541778(year - 2015) +0.844887528 W/m²; R² = 0.942430
# 2050 2.717500222   2.791163994
# 5M63 run 2020 48month
# frame4 quadratic fit: EEI = -0.003164968(year - 2020)^2 +0.075137023(year - 2020) +1.105042892 W/m²; R² = 0.826644
# frame4 linear fit: EEI = 0.054312931(year - 2020) +1.127578602 W/m²; R² = 0.818423
# 2050 0.505895215    2.759229566
# 5M64 run 2005 48month
# frame4 quadratic fit: EEI = 0.000859832(year - 2005)^2 +0.029327812(year - 2005) +0.474645167 W/m²; R² = 0.959348
# frame4 linear fit: EEI = 0.047882325(year - 2005) +0.408183537 W/m²; R² = 0.949764
# copy file404_48Month.csv  to _404EEI_48Month.csv
# 2050   3.540003616  2.564883279




#########################################################
# 28          plot28_ETl     ############################
#########################################################
#--- see 41 process 4 CERES files ---------------------
# plot28_ETl = 0 #  EEI simulates T linear add 0.00208°C for every 1 W/m²/month 
# "An EEI of 2 W/m² sustained over a decade would add roughly half a degree of warming"
# Piers Forster An EEI of 2 W/m² results in 0.5°C warming. Piers Forster slide
# Temperature accelerates 
# 
# https://www.youtube.com/watch?v=lx4k97DsrBU&t=700s
# https://bsky.app/profile/thomas-boettcher.bsky.social/post/3my6e6h2ius24
# Piers Forster 2 W/m²
# Piers Forster 2 W/m² in 10a make 0.5°C
# Piers Forster 2 W/m² in 1year makes 0.05°C
# Piers Forster 1 W/m² in 1 year warmes 0.025°C
# Piers Forster 1 W/m² in 1month warmes 0.00208°C 



#########################################################
# plot31_CO2_emission  ##############################
#########################################################
# plot31_CO2_emission =    3 
# 2026.10.15 plots using plot31_CO2_emission = 2
# 2026.10.15 plots using plot31_CO2_emission = 3 
# 2026.10.15 plots using plot31_CO2_emission = 4 



#########################################################
# plot31_CO2_emission  ##############################
#########################################################
# plot31_CO2_emission = 2, 3 
# 2026.10.15 plots using 


#########################################################
# plot32_CO2_emission  ##############################
#########################################################
# plot32_CO2_emission = 2, 3 
# 2026.10.15 plots using 3


#########################################################
# plot34_CO2  3 variable is complex
#   ##############################
#########################################################
# plot34_CO2_emission =    4   # 34.1 row 4 
# plot34_CO2_emission_mode = 4 # 2, 4 34.1 mode 
#      plot31__CO2_emission mode 1 # plot32__CO2_emission mode 2 # plot33__CO2_emission mode 3
# plot34_CO2_emission_mode = 2 # 34.1 mode 
# plot34_CO2 = 0
#
# 2026.10.15 plots using   plot34_CO2_emission = 4  plot34_CO2_emission_mode = 4
# bug 2 Yachsen auf der rechten Seite
# 2026.10.15 plots using    plot34_CO2_emission = 4  plot34_CO2_emission_mode = 4 plot34_CO2 = 0


#################################################################
# 41 process 4 CERES files 
#################################################################
#  open https://ceres-tool.larc.nasa.gov/ord-tool/srbavg
#      select file 3 
# 41.2 download CERES_EBAF-TOA_Ed4.2.1_TOA_Net_Flux_-_All-Sky_March-2000toAugust-2026.txt
#               CERES_EBAF-TOA_Ed4.2.1_TOA_Net_Flux_-_All-Sky_March-2000toSeptember-2026.txt
# 41.3 copy txt to work/_61_in__2026_08_EEI_CERES.txt
#                  read_csv/CERES_EBAF-TOA_Ed4.2.1_TOA_Net_Flux_-_All-Sky_March-2000toSeptember-2026.txt
# 41.4 in config.py set the path 
#       p61raw = "read_csv/CERES_EBAF-TOA_Ed4.2.1_TOA_Net_Flux_-_All-Sky_March-2000toSeptember-2026.txt" # raw CERES downloaded 
#
#      select file 1
# 41.6 download CERES_EBAF-TOA_Ed4.2.1_TOA_Shortwave_Flux_-_All-Sky_March-2000toAugust-2026.txt
#               CERES_EBAF-TOA_Ed4.2.1_TOA_Shortwave_Flux_-_All-Sky_March-2000toSeptember-2026.txt
# 41.7 copy txt to work/_66_TOA_Shortwave_Flux_All_Sky2026_08.txt
#                  read_csv/CERES_EBAF-TOA_Ed4.2.1_TOA_Shortwave_Flux_-_All-Sky_March-2000toSeptember-2026.txt
#      select file 2
# 41.10 download   CERES_EBAF-TOA_Ed4.2.1_TOA_Longwave_Flux_-_All-Sky_March-2000toSeptember-2026.txt
# 41.11 copy to   read_csv/CERES_EBAF-TOA_Ed4.2.1_TOA_Longwave_Flux_-_All-Sky_March-2000toSeptember-2026.txt
#      select file 4
# 41.14 download CERES_EBAF-TOA_Ed4.2.1_Incoming_Solar_Flux_March-2000toAugust-2026.txt
#                CERES_EBAF-TOA_Ed4.2.1_Incoming_Solar_Flux_March-2000toSeptember-2026.txt
# 41.15 copy txt to work/_66_TOA_Incoming_Solar_2026_08.txt
#                   read_csv/CERES_EBAF-TOA_Ed4.2.1_Incoming_Solar_Flux_March-2000toSeptember-2026.txt
# 61.18 run with play_61_EEI = 48 
# 61.19 copy dokumente/5_CO2_EEI_T/read_csv/_61c_out_ceres.csv to
# 61.20.1      dokumente/5_CO2_EEI_T/read_csv/42_EEI48month_2026_09.csv
############################ plot42_EEI_48month #####################################
# 42.22 run with play_61_EEI = 48
# 42.23 copy           work/61c_out_EEI.csv to 
# 42.24      read_csv/_42_EEI48month_2026_08.csv
# 41.25 old in main.py  line 298      data['ceres_42'] = pd.read_csv("read_csv/_42_EEI48month_2026_07.csv")
# 41.25 new in main.py  line 298      data['ceres_42'] = pd.read_csv("read_csv/_42_EEI48month_2026_08.csv")
# 41.26 works with august data plot42_EEI_48month = 4 
############################ plot43_eei_12month #####################################
# 43.27 run with play_61_EEI = 12
# 43.28 Duplizieren    work/61c_out_EEI.csv   to
# 43.29 paste to    read_csv/43_EEI12month_2026_09.csv
# 43.31 in main.py line 81  data['ceres_43'] = pd.read_csv("read_csv/43_EEI12month_2026_09.csv")
#
# 404.32 run with frame4 = 48 
#        EEI = 0.000844284(year - 2005)^2 +0.029596477(year - 2005) +0.473924168 W/m²; 
#        Figure 4  linear fit: EEI = 0.047885872(year - 2005) +0.408158029 W/m²; R² = 0.950318
# 404.33 the file            work/file404_48Month.csv is created by ceres_eei_frame4()
# 404.34  copy the file read_csv/_28_EEI_calc_Sep2026_48Month.csv
# 404.35  edit cees line 40 df28g = pd.read_csv("read_csv/_28_EEI_calc_Sep2026_48Month.csv") # made by frame4
#
# 28.36 run plot28_E_T = 5 ; a28_start = 2026.5 ; a28_offset = 1.5 
# 28.3
#
#         edit ceres line 63 df29g = pd.read_csv("read_csv/_28_EEI_calc_Sep2026_48Month.csv") # made by frame4
#
############################ play_66_OLR = 48 #####################################
# 41.37 in config.py set play_66_OLR = 48 
# 41.38 in config.py set line3_play = 66 
# 41.10 download   CERES_EBAF-TOA_Ed4.2.1_TOA_Longwave_Flux_-_All-Sky_March-2000toSeptember-2026.txt
# 41.11 copy to   read_csv/CERES_EBAF-TOA_Ed4.2.1_TOA_Longwave_Flux_-_All-Sky_March-2000toSeptember-2026.txt
# 41.39  ceres line 333 edit    df66b = convert66_txt_to_csv('read_csv/CERES_EBAF-TOA_Ed4.2.1_TOA_Longwave_Flux_-_All-Sky_March-2000toSeptember-2026.txt', 
#        df66c = create404_running_average( 'work/66b_OLR_raw.csv', 
#
# 41.18 in main.py  line 164       df66b = convert66_txt_to_csv('work/_66_TOA_OLR_all_sky_2026_07.txt', 
# 41.19 in main.py  line 164       df66b = convert66_txt_to_csv('work/_66_TOA_OLR_all_sky_2026_08.txt', 
# 41.20                                         the new file     work/66c_OLR.csv has the column OLR48
# 41.21 copy the new file  work/66c_OLR.csv has the column OLR48
# 41.22 to   read_csv/_45_OLR_48month_2026_08.csv
# 41.23 old in main.py  line 311     data['ceres_45'] = pd.read_csv("read_csv/_45_OLR_48month_2026_07.csv")
# 41.24 new in main.py  line 311     data['ceres_45'] = pd.read_csv("read_csv/_45_OLR_48month_2026_08.csv")
############################ play_67_albedo = 48 #####################################
# 41.25 no good in config.py set play_65_ASR = 48
# 41.26 config.py set play_67_albedo = 48
# 41.27 old in data_processing.py  line 307   with open('read_csv/_66_TOA_Shortwave_Flux_All_Sky2026_07.txt', 'r') as f:
# 41.28 new in data_processing.py  line 307   with open('work/_66_TOA_Shortwave_Flux_All_Sky2026_08.txt', 'r') as f:
# 41.29 old in data_processing.py  line 338   with open('read_csv/_66_TOA_Incoming_Solar_2026_07.txt', 'r') as f:
# 41.30 new in data_processing.py  line 338   with open('work/_66_TOA_Incoming_Solar_2026_08.txt', 'r') as f:
# 41.31 old in data_processing.py  line 361   with open('read_csv/_67_EEI_TOA_Net_Flux_2026_07.txt', 'r') as f:
# 41.32 new in data_processing.py  line 361   with open('work/_61_in__2026_08_EEI_CERES.txt', 'r') as f:
# 41.33 old in data_processing.py  line 387   with open('read_csv/_67_TOA_Longwave_Flux_2026_07.txt', 'r') as f:
# 41.34 new in data_processing.py  line 387   with open('work/_66_TOA_OLR_all_sky_2026_08.txt', 'r') as f:
############################ plot46_ASR = 2 #####################################
# 41.38  copy dokumente/5_CO2_EEI_T/work/_CERES_ASR.csv to
# 41.39       dokumente/5_CO2_EEI_T/read_csv/_46_ASR_48month_2026_08.csv
# 41.40 old in main.py  line 315      data['ceres_46'] = pd.read_csv("read_csv/_46_ASR_48month_2026_07.csv")
# 41.41 new in main.py  line 315      data['ceres_46'] = pd.read_csv("read_csv/_46_ASR_48month_2026_08.csv")                                               
############################ plot47_albedo48 #####################################
# 41.58 run with play_67_albedo = 48
# 41.59 copy dokumente/5_CO2_EEI_T/work/_CERES_albedo.csv to
# 41.60      dokumente/5_CO2_EEI_T/read_csv/_47_albedo_48month_2026_08.csv
# 41.61 old in main.py  line 320      data['ceres_47'] = pd.read_csv("read_csv/_47_albedo_48month_2026_07.csv")
# 41.62 new in main.py  line 320      data['ceres_47'] = pd.read_csv("read_csv/_47_albedo_48month_2026_08.csv")
#




#################################################################
# plot42_EEI_48month ############################################
############### see 41 process 4 CERES files ####################
# 42.1 open https://ceres-tool.larc.nasa.gov/ord-tool/srbavg
# 42.2 download CERES_EBAF-TOA_Ed4.2.1_TOA_Net_Flux_-_All-Sky_March-2000toSeptember-2026.txt
# 42.3 move to     read_csv/CERES_EBAF-TOA_Ed4.2.1_TOA_Net_Flux_-_All-Sky_March-2000toSeptember-2026.txt
# 42.4 run with play_61_EEI = 48
# 42.5 doublicate    work/61c_out_EEI.csv   to
# 42.6 paste to    read_csv/42_EEI48month_2026_09.csv
# 42.11 in main.py line 77  if plot42_EEI_48month > 0: # 
# 42.12    main.py line 78   change the path      data['ceres_42'] = pd.read_csv("read_csv/42_EEI48month_2026_09.csv")
# 42.18 set plot42_EEI_48month = 3  # 2,3,4,5 print EEI 48 month running mean
#
# 2026.10.15 plots  plot42_EEI_48month = 2
# 2026.10.15 plots  plot42_EEI_48month = 3
# 2026.10.20 plots  plot42_EEI_48month = 4
# 2026.11.23 plots  plot42_EEI_48month = 3


#################################################################
# plot43_eei_12month ############################################
############### see 41 process 4 CERES files ####################
# 43.1 open https://ceres-tool.larc.nasa.gov/ord-tool/srbavg
# 43.2 download CERES_EBAF-TOA_Ed4.2.1_TOA_Net_Flux_-_All-Sky_March-2000toSeptember-2026.txt
# 42.3 move to     read_csv/CERES_EBAF-TOA_Ed4.2.1_TOA_Net_Flux_-_All-Sky_March-2000toSeptember-2026.txt
# 43.4 run with play_61_EEI = 12
# 43.5 Duplizieren    work/61c_out_EEI.csv   to
# 43.6 paste to    read_csv/43_EEI12month_2026_09.csv
# 43.11 in main.py line 81  data['ceres_43'] = pd.read_csv("read_csv/43_EEI12month_2026_09.csv")
# 2026.10.15 plots plot43_eei_12month = 2
# 2026.10.15 plots plot43_eei_12month = 3
# 2026.11.23 plots plot43_eei_12month = 4


#################################################################
# part44_ceres_eei ############################################
############### old EEI processing ####################
# 44.1 open https://ceres-tool.larc.nasa.gov/ord-tool/srbavg
# 44.2 download CERES_EBAF-TOA_Ed4.2.1_TOA_Net_Flux_-_All-Sky_March-2000toJuly-2026.txt
# 44.3 copy txt to read_csv/_61_in__2026_07_EEI_CERES.txt
# 44.4 run with play_61_EEI = 12 the file /_61c_out_ceres.csv is produced 
#    /_61c_out_ceres.csv column EEI has the 12 month average
# 44.5 copy           tbd read_csv/_61c_out_ceres.csv
# 44.6 paste to        work/c44d_ceres.csv
# 2026.10.15 plots part44_ceres_eei = 3   # makes 3 month average
# 2026.10.15 plots part44_ceres_eei = 47  # makes same 12 month average best
# 2026.10.15 plots part44_ceres_eei = 36  # makes same 3 month average


#########################################################
#  plot45_OLR                ############################
#########################################################
# 1 open https://ceres-tool.larc.nasa.gov/ord-tool/srbavg
# 41.10 download CERES_EBAF-TOA_Ed4.2.1_TOA_Longwave_Flux_-_All-Sky_March-2000toAugust-2026.txt
# 41.11 copy to   read_csv/CERES_EBAF-TOA_Ed4.2.1_TOA_Longwave_Flux_-_All-Sky_March-2000toSeptember-2026.txt
# 45.12 in config.py set play_66_OLR = 48 
# 41.13 the new file  work/_66c_OLR.csv has the column OLR48 
#        copy to read_csv/_45_OLR_48month_2026_09.csv
# 41.22 to   read_csv/_45_OLR_48month_2026_08.csv    data['ceres_45'] = pd.read_csv("read_csv/_45_OLR_48month_2026_09.csv")
# plot45_OLR = 2 # 2, 3, 4 looks like simons 48 months. Outgoing Longwave Radiation OLR updated to 2026_07
# 2026.10.15 plots plot45_OLR = 2
# 2026.10.15 plots plot45_OLR = 3
# 2026.10.20 plots plot45_OLR = 3
# 2026.11.23 plots plot45_OLR = 4




#########################################################
# 46     plot46_ASR          ############################
#########################################################
# 1 open https://ceres-tool.larc.nasa.gov/ord-tool/srbavg
# 41.6 download CERES_EBAF-TOA_Ed4.2.1_TOA_Shortwave_Flux_-_All-Sky_March-2000toAugust-2026.txt
# 41.7 copy txt to work/_66_TOA_Shortwave_Flux_All_Sky2026_08.txt
# 41.14 download CERES_EBAF-TOA_Ed4.2.1_Incoming_Solar_Flux_March-2000toAugust-2026.txt
# 41.15 copy txt to work/_66_TOA_Incoming_Solar_2026_08.txt
# 41.26 config.py set play_67_albedo = 48
#       dokumente/5_CO2_EEI_T/work/_CERES_raw.csv is produced with column ASR
# 46.28 copy dokumente/5_CO2_EEI_T/work/_CERES_ASR.csv to
#            dokumente/5_CO2_EEI_T/read_csv_46_ASR_48month_2026_08.csv
# 46.30 looks like https://bsky.app/profile/leonsimons.com/post/3mwy3xgypts2y
#       line DataP423 df2['ASR'] = df2['sw_in'] - df2['sw_out']
# 2026.10.15 plots plot46_ASR = 2
# 2026.10.15 plots plot46_ASR = 3
# 2026.10.20 plots plot46_ASR = 2


#########################################################
# plot47_albedo48 ############################
#########################################################
# 47.1 open https://ceres-tool.larc.nasa.gov/ord-tool/srbavg
# 41.6 download CERES_EBAF-TOA_Ed4.2.1_TOA_Shortwave_Flux_-_All-Sky_March-2000toAugust-2026.txt
# 41.7 copy txt to work/_66_TOA_Shortwave_Flux_All_Sky2026_08.txt
# 41.14 download CERES_EBAF-TOA_Ed4.2.1_Incoming_Solar_Flux_March-2000toAugust-2026.txt
# 41.15 copy txt to work/_66_TOA_Incoming_Solar_2026_08.txt
# 41.58 run with play_67_albedo = 48
# 41.59 copy dokumente/5_CO2_EEI_T/work/_CERES_albedo.csv to
# 41.60      dokumente/5_CO2_EEI_T/read_csv/_47_albedo_48month_2026_08.csv
# 2026.10.15 plots plot47_albedo48 = 4
# 2026.10.20 plots plot47_albedo48 = 4

#########################################################
# 48   plank48_= 5 #       plank feedback   #############
#########################################################
# https://substack.com/home/post/p-221922327 Figure 3
# Tom Harris starts at Februar 2003 plank surface radiation 0...2.5W/m/m
# 4year averge era4 T is 0.74°C  0.740300°C
# plank48_= 5 # plank feedback is 68_ERA temperature * 3.22
# run play68_ERA = 1461 creates work/_68_out.csv data_processing_create68_running_average()
# copy /_68_out.csv to work/_48_era5_in.csv
#       
#          Alle Linienstile (linestyle)
#
#         Ersetzt den Bindestrich - in Ihrem Beispiel:
#         • '-' : Durchgezogene Linie (Solid)
#         • '--' : Gestrichelte Linie (Dashed)
#         • '-.' : Strich-Punkt-Linie (Dash-dot)
#         • ':' : Gepunktete Linie (Dotted)
#         • '' oder ' ' (Leerzeichen) : Keine Linie (zeigt nur Marker)
#         • '.' : Punkt (Punktgröße sehr klein)
#         • ',' : Pixel (1x1 Pixel)
#         • 'o' : Kreis / Circle
#         • 'v' : Dreieck nach unten
#         • '^' : Dreieck nach oben
#         • '<' : Dreieck nach links
#         • '>' : Dreieck nach rechts
#
# def load48_plank_T():
#     return pd.read_csv("work/_48_era5_in.csv")
# 2026.10.30 plots plank48 = 3 # 3 , 5
# 2026.10.30 plots plank48 = 5
# chat01:
# /Users/thomasboettcher/Documents/Python/5_CO2_EEI_T/work/_68_out.csv
#   reduce this file to only monthly numbers and copy in this workdir
# ---------
#  The source is daily (31,696 rows, 1940-01-01 through 2026-10-11
#     import csv; from collections import defaultdict; from decimal import Decimal; from pathlib import Path; source=Path("work/_68_out.csv"); target=Path("_68_out_monthly.csv"); groups=defaultdict(list); fields=None
#     with source.open(newline="") as handle:
#      reader=csv.DictReader(handle); fields=reader.fieldnames
#     for row in reader: groups[row["date"][:7]].append(row)
#     with target.open("w", newline="") as handle:
#      writer=csv.DictWriter(handle, fieldnames=fields); writer.writeheader()
#           for month, rows in sorted(groups.items()):
#       output={"date": month + "-01"}
#       for field in fields[1:]:
#        values=[Decimal(row[field]) for row in rows if row[field] != ""]
#        output[field]=format(sum(values) / len(values), ".6f") if values else ""
#       writer.writerow(output)
#     print(f"Wrote {len(groups)} monthly rows to {target}")
#  Wrote 1042 monthly rows to _68_out_monthly.csv
# chat02:
# visualize
# -----------------------
# copy _68_out_monthly.csv to work/_48monthly_era5_in.csv
# plotting.py line 1085
# ax48.plot(data['plank4']["decimal_year"], (data['plank4']["temp_average"] - 0.74) * 3.22, ':'
# plotting.py line 1089 48.48 save as file 
# file 48_plank_FB1_out.csv is created   with 2 columns decimal_year and FB1 values in W/m/m
#         copy to work/_49_in_plank_FB1.csv
#
# 2026.10.31 plots   plank48 = 3



######################################################################
# 49     plot49 = 4 #     plot49 = plank48 - plot45_OLR missing #####
######################################################################
# https://substack.com/home/post/p-221922327 Figure 3
# plot49 = 4  # plot49 = plank48 - plot45_OLR missing   long wave radiation absorbed within the atmosphere
# Tom Harris starts at Februar 2003 plank surface radiation 0...2.5W/m/m
# 4year averge era4 T is 0.74°C  0.740300°C
# plank48_= 5 # plank feedback is 68_ERA temperature * 3.22
# run play68_ERA = 1461 creates work/_68_out.csv data_processing_create68_running_average()
# copy /_68_out.csv to work/_48_era5_in.csv
# if plot45_OLR == 3:         outward_right =  ( 2.5 *  yr_60 ) - yr_150
#         2.5 *  yr_60 = 150  
#         3 *  yr_60   = 180
#            yr_60 = 50
# chat03:
#  Make python code.
# import     /work/_49_in_plank_FB1.csv with column FB1
# import     /work/_49_OLR_48month_2026_08.csv with column OLR48
# when decimal_year is same, add FB1 and OLR48
# store result in a new csv file
# -----
# main.py line 436 if plot49 > 0:        create49_fb1_olr48_sum(
#          "work/_49_in_plank_FB1.csv",
#          "work/_49_OLR_48month_2026_08.csv",
#          "work/_49_FB1_plus_OLR48.csv",        )
#
# data_processing line 492 merged["FB1_plus_OLR48"] = 240 + merged["FB1"] - merged["OLR48"]
#         240 W /m² is the average 
# 2026.10.31 plots   plot49 = 4



#########################################################
# plot52_delta_CO2_red_bars ############################
#########################################################
# delta 2025 = 2.74 ppm
# 
# 2026.10.15 plots plot52_delta_CO2_red_bars = 3 # (3=print numbers)


#--------------------------------------------------------
# plot53_CO2_orange2025 ---------------------------------
#--------------------------------------------------------
# plot53_CO2_orange2025 = 3 # no curve is visible 3# 
# plot53_CO2_orange2025 = 4 # no curve is visible


#--------------------------------------------------------
# plot54_Glen_delta_on ---------------------------------
#--------------------------------------------------------
# plot54_Glen_delta_on = 4 # no curve is visible 3, 4 



#########################################################
# 55     plot55_population_on ###########################
#########################################################
# text55 = "Green line: Earth Population in billion                                               55"
# plot55_population_on = 5 # 5 word with y axis right
#
# 2026.10.15 plots plot55_population_on = 5 # 5 word with y axis right



#--------------------------------------------------------
# plot56_delta_CO2_4years ---------------------------------
#--------------------------------------------------------
# plot56_delta_CO2_4years = 3 # no curve is visible 3, 4 




#########################################################
# 60    play_60_EEI_T = 12   ############################
#########################################################
#--- see 41 process 4 CERES files ---------------------
# Piers Forster slide:
# "An EEI of 2 W/m² sustained over a decade would add roughly half a degree of warming"
# Piers Forster An EEI of 2 W/m² results in 0.5°C warming. Piers Forster slide
# Temperature accelerates 
# 
# https://www.youtube.com/watch?v=lx4k97DsrBU&t=700s
# https://bsky.app/profile/thomas-boettcher.bsky.social/post/3my6e6h2ius24
# Piers Forster 2 W/m²
# Piers Forster 2 W/m² in 10a make 0.5°C
# Piers Forster 2 W/m² in 1year makes 0.05°C
# Piers Forster 1 W/m² in 1 year warmes 0.025°C
# Piers Forster 1 W/m² in 1month warmes 0.00208°C 
#
#
# how much does an earth energy imbalance of
# 1 W/m² 
# warm the earth in 1 month - in °C ?
# https://chatgpt.com/c/6ae8e844-54e4-83ed-91fa-64429b9a04b7
# An Earth energy imbalance of 1 W/m² sustained for one month would warm the Earth by approximately:
# 0.0053 °C
# This is a simplified estimate assuming all excess energy is absorbed by the Earth's system and distributed uniformly.
# Calculation
# 1. Energy imbalance: 1 W/m²  = 1 J /s / m² 
# 2. Energy accumulated in one month (30 days): E = 1 * 30 * 24 * 3600 = 2.592 * 10^6 J/m² 
# 3. Earth's effective heat capacity (atmosphere, ocean, land):
# For a simplified estimate, use the heat capacity of the entire ocean mixed layer (approximately 50 m deep):
# C\approx 2.05\times10^8\ \mathrm{J/(m^2 K)}
#  C = 2.05 * 10^8  J (  m² * K  ) 
#
# 4. Temperature increase:  dT = E / C =  2.592 * 10^6 / 2.05 * 10^8 = 0.0126°C
# 
# Important distinction
#     The answer depends strongly on how much of the Earth's system is included:
#     Assumption	Warming in one month
#     50 m ocean mixed layer	0.0126 °C
#     100 m ocean mixed layer	0.0063 °C
#     700 m ocean layer	0.0009 °C
#
# how much does an earth energy imbalance of
# 1 W/m² 
# warm the earth atmosphere in 1 month - in °C ?




#########################################################
# 61    play_61_EEI = 12   ##############################
#########################################################
#--- see 41 process 4 CERES files ---------------------
# 61.1 open https://ceres-tool.larc.nasa.gov/ord-tool/srbavg
# https://ceres-tool.larc.nasa.gov/ord-tool/srbavg
# 61.2  https://ceres.larc.nasa.gov/data/
# 61.3 https://ceres-tool.larc.nasa.gov/ord-tool/jsp/EBAFTOA421Selection.jsp
# 61.4 t.boettcher@directbox.com enter email adress
# 61.5 Order Data - left mouse click
# 61.6 select
# 61.7 global mean
# 61.8 Visualize Data - left mouse click
# 61.9 global mean https://ceres-tool.larc.nasa.gov/ord-tool/srbavg
# 61.10 select first item
# 61.11 CERES_EBAF-TOA_Ed4.2.1 - Global Data Charts up to Feb. 2026 is shown
# 61.12 six small curves are shown
# 61.13 select item 3 Label TOA Net Flux All Sky -10 to +10 W/m/m monthly values
# 61.14 big window appears with one curve only
# 61.15 left mouse select save Data as ASCII File
# 61.16.1 CERES_EBAF-TOA_Ed4.2.1_TOA_Net_Flux_-_All-Sky_March-2000toFebruary-2026.txt is downloaded
# 61.16.2 CERES_EBAF-TOA_Ed4.2.1_TOA_Net_Flux_-_All-Sky_March-2000toJuly-2026.txt is downloaded
# 61.17.1 rename      to _61_in__2026_02_EEI_CERES.txt and save to dokumente/5_CO2_EEI_T/read_csv/
# 61.17.2 rename      to _61_in__2026_07_EEI_CERES.txt and save to dokumente/5_CO2_EEI_T/read_csv/
# 61.18 run with play_61_EEI = 48 
# 61.19 copy dokumente/5_CO2_EEI_T/read_csv/_61c_out_ceres.csv to
# 61.20.1      dokumente/5_CO2_EEI_T/read_csv/_42_EEI48month_2026_02.csv
# 61.20.2                           'read_csv/_42_EEI48month_2026_07.csv', 
# 61.21 run   plot42_EEI_48month=2 reading new _42_EEI48month_2026_02.csv file
# 
# 61.22 run with play_61_EEI = 12 
# 61.23 copy dokumente/5_CO2_EEI_T/read_csv/_61c_out_ceres.csv.csv to
#       dokumente/5_CO2_EEI_T/read_csv/_43_EEI12month_2026_02.csv
# 61.24 run   plot43_eei_12month=3 reading new _43_EEI12month_2026_02.csv file
#
# 2026.10.25 plots play_61_EEI = 12    # 12, 24, 36, 48 create 1..12..48..99 CERES EEI.csv 
####### o k ##################################################
# 2026.11.23 plots   line1_play = 61 and lay_61_EEI = 48 better average


##################################################################
# 62     play_62_EEA = 12       Earth Energy Accumulated #########
##################################################################
# --- see 41 process 4 CERES files ---------------------
# ----------------------------------------------
# old 62.21 open
# https://ceres-tool.larc.nasa.gov/ord-tool/srbavg
#  old_62.22 select first item
#  old_62.23 CERES_EBAF-TOA_Ed4.2.1 - Global Data Charts up to Feb. 2026 is shown
#  old_62.24 six small curves are shown
#  old_62.25 select item 2 Label TOA Long Wave Flux All Sky 235 to 245 W/m/m monthly values
#  old_62.26 big window appears with one curve only
#  old_62.27 left mouse select save Data as ASCII File
#  old_62.28.1 CERES_EBAF-TOA_Ed4.2.1_TOA_Longwave_Flux_-_All-Sky_March-2000toFebruary-2026.txt is downloaded
#  old_62.28.2 CERES_EBAF-TOA_Ed4.2.1_TOA_Longwave_Flux_-_All-Sky_March-2000toJuly-2026.txt is downloaded
#  old_62.29.1 rename      to _62_in__2026_02_Longwave.txt and save to dokumente/5_CO2_EEI_T/read_csv/
#  old_62.29.2 rename      to _66_TOA_OLR_all_sky_2026_07.txt and save to dokumente/5_CO2_EEI_T/work/
#  old_62.30.1 run with play_62_CERES = 48
#    read read_csv/_62_in__2026_02_Longwave.txt main 124
#    output1 read_csv/_62b_LongWave.csv'
#  old_62.30.2 run with play_66_OLR = 48
#  old_62.31.1 run with play_62_CERES = 48
#    input1  read_csv/_62_in__2026_02_Longwave.txt main 124
#    input2  read_csv/_42_EEI48month_2026_02.csv   main 141
#    output2 read_csv/_62c_LongWave.csv with column LongWave for  48 month running average 
#    output3.1 read_csv/_62e_LongWave.csv with column EEI copy from input2 for  48 month running average 
#    output3.2 read_csv/_62e_LongWave.csv with column LongWave for  48 month running average 
#    output3.3 read_csv/_62e_LongWave.csv with column OLR_EEI = LongWave + EEI   48 month running average 
#  old_62.32.1 copy dokumente/5_CO2_EEI_T/read_csv/_62e_LongWave.csv to
#         dokumente/5_CO2_EEI_T/read_csv/_45_OLR_EEI_48month_2026_02.csv
#  old_62.32.2 copy dokumente/5_CO2_EEI_T/work/_66c_OLR.csv to
#           dokumente/5_CO2_EEI_T/read_csv/_45_OLR_48month_2026_07.csv file, column OLR48 
# Tom Harris on substack https://substack.com/@drtomharris/note/c-366539763
#     Thanks, yes it is a 36 month rolling average.
#     The EEA is simply a monthly rolling sum of the monthly (36m smoothed) EEI, 
#     then multiplied by a constant 16.087 to convert it to ZJ. 
#     1 W/m2 is 1 joule per second per square meter. 
#     The constant above is seconds per month x area of Earth / 10^21 (zeta)
#  python how to sum up 62c_EEA.csv column EEI36 and store it to new column EEA
#  1. CSV-Datei einlesen
#  df = pd.read_csv("62c_EEA.csv")
# 2. Laufende Summe (kumulierte Summe) bilden und in 'EEA' speichern
# df["EEA"] = df["EEI36"].cumsum()
# 3. CSV-Datei speichern
# df.to_csv("62c_EEA_aktualisiert.csv", index=False)
#  python how to sum up 62c_EEA.csv column EEI36 and multiply with 1.23    and store it to new column EEA
#      play_62_EEA = 12 line4_play = 62
# 2026.10.25 plots play_62_EEA = 12 line4_play = 62
####### o k ##################################################



##################################################################
# 63     play_63_CB = 5      Carbon Brief CO2 cummulated #########
##################################################################
# 63.1 open
# https://ourworldindata.org/grapher/cumulative-co-emissions?country=OWID_WR~OWID_WRL
# 63.2 select item world (a red hockex stick is visible 1.8tntCO2) (1800GtCO2)
# 63.3        Download item below the curve  
# 63.4        right item Data (not visualization)
# 63.5        Download displayed data with 275 rows
# 63.6        zip with cumulative-co-emissions.csv is downloaded
# 63.7        Duplizieren ; rename as work/63a_cumulative-co-emissions_world.csv
# 63.
# 63.
# 63.
#             play_63_CB =5=world     plan    play_63_CB=2=germany..
#
# 2026.10.25 plots   line3_play = 63 and play_63_CB = 5
####### o k ##########################################################



##################################################################
# 64    play_64_ASR_anomaly #########   _64_in__2026_02_ASR_anomaly.txt
##################################################################
# play_64_ASR_anomaly = 12 # absorbed solar radiation ASR = 1.48 W/m² 
# 64.1 open
# https://ceres-tool.larc.nasa.gov/ord-tool/srbavg
# 64.2 select first item
# 64.3 CERES_EBAF-TOA_Ed4.2.1 - Global Data Charts up to Aug. 2026 is shown
# 64.4 six small curves are shown
# 64.5 select item 1 Label TOA ShortWave Flux All Sky 90 to 110 W/m/m monthly values
# 64.6 big window appears with one curve only
# 64.7 left mouse select Show Anomaly
# 64.8 TOA ShortWave Flux All Sky -3 to 3 W/m/m monthly values shows
# 64.9 left mouse select save Data as ASCII File
#       CERES_EBAF-TOA_Ed4.2.1_anom_TOA_Shortwave_Flux_-_All-Sky_March-2000toAugust-2026.txt
# 64.10 CERES_EBAF-TOA_Ed4.2.1_anom_TOA_Shortwave_Flux_-_All-Sky_March-2000toFebruary-2026.txt is downloaded
# 64.11                                rename move     to work/64a_in__2026_08_ASR_anomaly.txt 
# 64.12 run with play_64_ASR_anomaly = 12
#    read     work/64a_in__2026_08_ASR_anomaly.txt   main.py 
#    output1 read_csv/_64b_ASR.csv')
#    output2 read_csv/_64c_ASR.csv'
# 53 copy dokumente/5_CO2_EEI_T/read_csv/_64c_ASR.csv to
#         dokumente/5_CO2_EEI_T/read_csv/_47_ASR_12month_2026_02.csv
# 54 run with play_64_ASR_anomaly = 48
#    read read_csv/_64_in__2026_02_ASR_anomaly.txt   main.py 
#    output1 read_csv/_64b_ASR.csv')
#    output2 read_csv/_64c_ASR.csv'
# 55 copy dokumente/5_CO2_EEI_T/read_csv/_64c_ASR.csv to
#         dokumente/5_CO2_EEI_T/read_csv/_48_ASR_48month_2026_02.csv
# plan txt to csv to png play 64 
# ocean stratification https://bsky.app/profile/thomas-boettcher.bsky.social/post/3mj7zx7fzsc26
# https://drtomharris.substack.com/p/the-great-decoupling-how-ocean-stratification
# http://www.ocean.iap.ac.cn/ftp/images_files/Stratification_global_time_series.txt
#
# https://www.nature.com/articles/s43247-026-03427-w#
# https://bsky.app/profile/thomas-boettcher.bsky.social/post/3miz5mmll3k2z
# 2026.10.25 plots   line3_play = 64 and play_64_ASR_anomaly = 12 
# 2026.10.25 plots   line3_play = 64 and play_64_ASR_anomaly = 24



##################################################################
# 65      play_65_ASR                                    #########   
##################################################################
# 2026.11.23 plots play_65_ASR=48  line4_play = 65  better average



##################################################################
# 66    play_66_OLR                                      #########   
##################################################################
# 41.37 in config.py set play_66_OLR = 48 
# 41.38 in config.py set line3_play = 66 
# 41.10 download   CERES_EBAF-TOA_Ed4.2.1_TOA_Longwave_Flux_-_All-Sky_March-2000toSeptember-2026.txt
# 41.11 copy to   read_csv/CERES_EBAF-TOA_Ed4.2.1_TOA_Longwave_Flux_-_All-Sky_March-2000toSeptember-2026.txt
# 41.39  ceres line 333 edit    df66b = convert66_txt_to_csv('read_csv/CERES_EBAF-TOA_Ed4.2.1_TOA_Longwave_Flux_-_All-Sky_March-2000toSeptember-2026.txt', 
#        df66c = create404_running_average( 'work/66b_OLR_raw.csv', 
#
# 2026.11.23 plots   line3_play = 66 and play_66_OLR  = 48 better average





#########################################################
# 67    play_67_albedo     ##############################
#########################################################
# Calculate Albedo: Compute planetary or surface albedo by 
# dividing the upward shortwave radiation flux (toa_sw_all) 
# by the incoming solar radiation (solar_mon).
#  67.1 open  https://ceres-tool.larc.nasa.gov/ord-tool/srbavg
#  67.2       https://ceres.larc.nasa.gov/data/
#  67.3       https://ceres-tool.larc.nasa.gov/ord-tool/jsp/EBAFTOA421Selection.jsp
#  67.4 t.boettcher@directbox.com enter email adress
#  67.5 Order Data - left mouse click
#  67.6 select
#  67.7 global mean
#  67.8 Visualize Data - left mouse click
#  67.9 global mean https://ceres-tool.larc.nasa.gov/ord-tool/srbavg
#  67.10 select first item
#  67.11 CERES_EBAF-TOA_Ed4.2.1 - Global Data Charts up to Feb. 2026 is shown
#  67.12 six small curves are shown
#  67.13 select item 1 Label TOA Shortwave Flux All Sky 90 to +110 W/m/m monthly values
#  67.14 big window appears with one curve only
#  67.15 left mouse select save Data as ASCII File
# 67.16 download CERES_EBAF-TOA_Ed4.2.1_TOA_Shortwave_Flux_-_All-Sky_March-2000toAugust-2026.txt
# 67.17 copy txt to work/_66_TOA_Shortwave_Flux_All_Sky2026_08.txt
# 67.18 select Parameter Solar Flux
# 67.19 global mean
# 67.20 Visualize Data - left mouse click
# 67.21 big window appears with one curve only 325 to 360 W/m2
# 67.22 left mouse click window gets big 328 to 352 W/m2
# 67.23 left mouse select save Data as ASCII File
# 67.24 download CERES_EBAF-TOA_Ed4.2.1_Incoming_Solar_Flux_March-2000toAugust-2026.txt
# 67.25 copy txt to work/_66_TOA_Incoming_Solar_2026_08.txt
# 67.30 download CERES_EBAF-TOA_Ed4.2.1_TOA_Net_Flux_-_All-Sky_March-2000toJuly-2026.txt
# 67.31 copy to 'read_csv/_67_EEI_TOA_Net_Flux_2026_07.txt'
# 67.35 download CERES_EBAF-TOA_Ed4.2.1_TOA_Longwave_Flux_-_All-Sky_March-2000toJuly-2026.txt
# 67.36 copy to 'read_csv/_67_EEI_TOA_Net_Flux_2026_07.txt'
# 67.31 with   play_67_albedo = 48  work/_CERES_albedo.csv is created with averaged albedo48 column
# 67.33 copy to work/_67_albedo48months_2026_08.csv'
# 2026.10.20 play_67_albedo = 48 
# 2026.10.26 play_67_albedo = 12 same as  https://bsky.app/profile/climatecasino.net/post/3mypajgq73c2f
# 2026.11.23 plots play_67_albedo=48  line3_play = 67  better average



#########################################################
# 68   play68_ERA          ##############################
#########################################################
# 68.0 note https://bsky.app/profile/climatecasino.net/post/3mxoo2l7acs26 made a 4 years 
#  running average plot with this path 
# 68.1 browse https://sites.ecmwf.int/data/climatepulse/data/series/era5_daily_series_2t_global.csv
# 68.2 make empty csv file work/empty.csv
# 68.3 open https://sites.ecmwf.int/data/climatepulse/data/series/era5_daily_series_2t_global.csv
# 68.4 select all and copy
# 68.5 in csv file work/_era5_empty.csv paste all
# 68.6a save as work/_68_era5_daily_series_2026_10_13.csv and delete the first lines with #
# 68.6b save as work/68_era5_daily_series_2026_10_30.csv and delete the first lines with #
#       the columns are date,2t,clim_91-20,ano_91-20,status
# 68.7 the column ano_91-20 are the temperature data 
# 68.8 in config.py declare   play68_ERA = 48
# 68.10 the main.py part lin2 266
# 68.15  call data_processing_create68_running_average for global era5 temperature from main
# 68.17 DP read work/_68_era5_daily_series_2026_10_13.csv data-frame
# 68.33 data_processing.py end line 507 (end perform averaging for play68_ERA )
# 68.39 main.py line 377 read  work/_68_out.csv into  'era_68'
# 68.44 plotting.py line 1044 plot era_68 data
#
#  https://pulse.climate.copernicus.eu/
#  https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels?tab=download
#  https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels?tab=download
#  https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels
#        https://earthkit.ecmwf.int/
#
# https://medium.com/@schrapff.ant/global-warming-levels-explained-with-data-code-0322f9f8fdb3
# # Load GMST data
# df = pd.read_csv("gmst_annual.csv")
# Ensure clean ordering
# df = df.sort_values(["scenario", "year"]).reset_index(drop=True)
# 1. Compute the 1850–1900 baseline average
# baseline = df.loc[df["year"].between(1850, 1900), "gmst_C"].mean()
# 2. Apply the 20-year centred rolling mean per scenario
# df["gmst_20yr"] = (
#    df.groupby("scenario")["gmst_C"]
#      .transform(lambda x: x.rolling(window=20, center=True, min_periods=20).mean())
#)
# 3. Subtract the 1850–1900 baseline
# df["gmst_20yr_anomaly"] = df["gmst_20yr"] - baseline
#
# • copernicus_monthly_offset_C: Der offizielle monatliche Offset von Copernicus (von 0,80 °C im Juli/August bis 0,96 °C im Januar/Februar).
# • daily_interpolated_offset_C: Ein über die Monatsmitten hinweg geglätteter Tages-Offset 
#       ohne harte Stufensprünge an den Monatswechseln 
#       (inklusive Mittelwertbildung am 29. Februar gemäß Copernicus-Methodik).
# • copernicus_annual_offset_C: Der konstante Jahres-Offset (0,88 °C) als Vergleichswert.
#

#
# https://github.com/tsjuri/earthindicators/blob/main/data/era5_live_tail.txt
# https://github.com/tsjuri/earthindicators/blob/main/scripts/build_era5.py
# https://github.com/tsjuri/earthindicators/blob/main/data/era5_t2_global_daily.csv
# https://sites.ecmwf.int/data/climatepulse/data/series/era5_daily_series_2t_global.csv
#
# 2026.10.20 works with play68_ERA = 1095 # 1461, 1095, 720, 365, 24  
# 2026.10.31 works with play68_ERA = 1461 and line5_play = 68
# 2026.11.01 works with play68_ERA = 1461 and line5_play = 68


##################################################################
# 69     play69_AA = 0 #   albedo anomaly      ###################
##################################################################
# 69.1 open https://ceres-tool.larc.nasa.gov/ord-tool/srbavg
# 69.2 select first item
# 69.3 CERES_EBAF-TOA_Ed4.2.1 - Global Data Charts up to Aug. 2026 is shown
# 69.4 six small curves are shown
# 69.5 select item 1 Label TOA ShortWave Flux All Sky 90 to 110 W/m/m monthly values
# 69.6 big window appears with one curve only
# 69.7 left mouse select Show Anomaly
# 69.8 TOA ShortWave Flux All Sky -3 to 3 W/m/m monthly values shows
# 69.9 left mouse select save Data as ASCII File
# 69.10      CERES_EBAF-TOA_Ed4.2.1_anom_TOA_Shortwave_Flux_-_All-Sky_March-2000toAugust-2026.txt is downloaded
#                  year month   data
#                  2000 03 1.01...
#                  2026 08 -0.90
# 69.11      open rename Bewegen     to work/69a_AA_Albedo_anomaly_2026_08.txt 
# 69.12  config.py   play69_AA = 12     line 56 
# 69.13  config.py   play69_AA_in = "69a_AA_Albedo_anomaly_2026_08.txt" input filename
# 69.14  config.py   line3_play = 69
# 69.15  config.py   c69 = "#1652D490"
# 69.16  config.py   y_69min = -2   # albedo anomaly in W/m2 
# 69.20  main.py   line 267  if play69_AA > 1: # 
# 69.22  main.py   line 268  df69b = convert_ceres_to_csv( play69_AA_in,  // input file
# 69.23  main.py   line 269                        'work/69b_AA.csv') // output file
# 69.24  main.py   line 270                        'AlbedoA' is new column in 69b_AA.csv'
# 69.25             print(f"main_271: create albedo work/69b_AA.csv  69.25 ={play69_AA}")
# 69.31 main.py    output column name for average
# 69.32            df69c = create67_running_average( 'work/69b_AA.csv',   # 69.32 input file name   part 67.37
# 69.33            output file name 'work/69c_AA.csv',   
# 69.39 data_processing.py line 280  part 67.39 read csv with raw ceres data into data-frame
# 69.39                      df = pd.read_csv(input_csv) # 'work/69b_AA.csv
# 69.45 data_processing.py   part 67.45 mean value (read column column_read)(store in column_average)
# 69.51 data_processing.py   df_output.to_csv(output_csv, index=False, float_format='%.6f') # 69.51
# 69.52 main.py              print(f"main_289:   part 69.52   play69_AA   ={play69_AA}") 
# 69.56 main.py    data['ceres_69'] = pd.read_csv("work/69c_AA.csv") # 69.56 read into data field
# 69.57 main.py            print(f"main_386: 64.57 read 69c_AA.csv  play69_AA ={play69_AA}") 
# 69.62 plotting.py 1259   make axis   ax69 = ax1.twinx()  
# 69.63                    ax69.plot(data['ceres_69']["decimal_year"], data['ceres_69']["AA12"], '-',   
# 69.69                    ax69.set_ylim(y_69min, y_69max)            # 69.69 scale the plot field
# 69.70                    print(f"plot1265:  69.70 ={play69_AA}")
# 69.72                    plot8_right_y_axe_for_C_69( ax69 , 0 ) # call   # 69.72 call  plotting.py 562
# 69.74 plotting.py 562 def plot8_right_y_axe_for_C_69(ax69,right62):       # 69.74 plotting.py 562
# 69.77             566    elif play69_AA > 0 and line3_play == 69:        # 69.77 configure right y axis line 3
# 69.82                    label the right y axis   ax69.set_ylabel("Albedo Anomaly [W/m2]     69"
# 69.84 plotting.py  574   scale the right y axis plotting.py 574
# 69.85 text.py line 347   write text   elif play69_AA > 0 and line3_play == 69:  
# 69.86                    write text f"AA    Albedo Anomaly in  [W/m²]     sw in / sw out           moving average {play69_AA} month    69"






#########################################################
# 71     plot71_temperature   ##############################
#########################################################
# reescatophuls works
# https://parisagreementtemperatureindex.com/gwfs-2-quadratic/
#
#    From 1970 -> July 2000, use the Loess-30-year-trend
#    From Aug 2000 -> 2050 use the quadratic best fit line:
#        (0.000617965091650558 * date*date) – (2.45858656778789*date) + 2446.05792853123
#        This quadratic best fit line has been calculated using the Copernicus ERA5 Data from 1995 to September 2025.
#
# reescatophuls works
#  def T_model71_copy1(t):
#      return 0.000617965091650558 * t**2 - 2.45858656778789 * t + 2446.05792853123
#  "red @reescatophuls.bsky :  Temperature = 0.000618t² - 2.459 t + 2446.0579"
#  "red quadratic Temperature = 0.000618t² - 2.459 t + 2446.0579 in °C  71"
# 
# https://parisagreementtemperatureindex.com/gwfs-2-quadratic/
# (0.000617965091650558 * date*date) – (2.45858656778789*date) + 2446.05792853123
# 71.44 models.px line 500
def T_71_rees(t):
    return 0.000617965091650558 * t**2 - 2.45858656778789 * t + 2446.05792853123
# 2026.10.22 plots plot71_temperature = 2
# 2026.10.22 plots plot71_temperature = 3
# 2026.12.07 plots plot71_temperature = 5


#########################################################
# 72     plot72_AESS_T     ##############################
#########################################################
#
# plot72_AESS_T= 4 # apparent Earth system sensitivity (AESS=7.7°C)
#       red72_text="AESS_T Apparent Earth System Sensitivity = 8°C * log2(CO2/C0) 72"
# 7.2 plot72_AESS_T # dT=ECS*log2(C/C0) # T560ppm=AESS*log2(560/280) 
# AESS=7.7°C  # (Judd 2024)
# https://www.science.org/doi/10.1126/science.adk3705) 
        # 2025
# https://www.annualreviews.org/content/journals/10.1146/annurev-earth-032320-064209
#
#
# def T_model72(t):
#          CO2= 0.0132251 * t**2 - 51.0337 * t + 49536.7 # Glen formula
#          log2_value = np.log2(CO2/C280)
#          AESS=8 # apparent Earth system sensitivity (AESS=7.7°C)
#          temp72=AESS * log2_value
#          return temp72
#        
#        years72 = np.arange(x_frame1_min, x_frame1_max + 1 )
#
#        T_72values = T_model72(years72)
# # 72.44 call define T_72: from models.py line 540   
def T_72(t):
          CO2= 0.0132251 * t**2 - 51.0337 * t + 49536.7 # Glen formula
          log2_value = np.log2(CO2/C280)
          AESS=8 # apparent Earth system sensitivity (AESS=7.7°C)
          temp72=AESS * log2_value
          return temp72
# 2026.10.22 plots plot72_AESS_T = 2
# 2026.10.22 plots plot72_AESS_T = 3
# 2026.12.07 plots plot72_AESS_T = 5

#########################################################
# 73     plot73_ECS_T     ##############################
#########################################################
# plot73_ECS_T Earth Climate sensitivity 
# 7.3  dT=ECS*log2(C/C0) # T560ppm=ECS*log2(560/280) 
#
#
def T_model73_not_used(t):
    """Earth Climate Sensitivity (ECS) model"""
    CO2 = 0.0132251 * t**2 - 51.0337 * t + 49536.7
    log2_value = np.log2(CO2 / C280)
    ECS = 4.5
    return ECS * log2_value
#
#
def T_73(t):
           CO2= 0.0132251 * t**2 - 51.0337 * t + 49536.7 # Glen formula
           log2_value = np.log2(CO2/C280)
           ECS = 4.5
           temp73 = ECS * log2_value
           return temp73
# 2026.12.07 plots plot73_ECS_T = 5



#########################################################
# 74   plot74_GIS_T   GISS   Hansen temperature #########
#########################################################
#
# 74.1 goto https://data.giss.nasa.gov/gistemp/zonal_means/  
#      only 2026.3 data 
# 74.2 set plot Type = Time series
# 74.3 set Base Period 1880 1920
# 74.4 select download csv
#         12-month global means vs 1880-1920
#         Years (12 month running mean) 
#         copy and paste to 
# 74.5 read_csv/74_GISS_2026_04.txt
# 74.6 select download csv
#      download global.csv copy to 
# 74.7 read_csv/74_GISS_2026_04.csv
#      change old headline    12-month global means vs 1880-1920
#                              Year,Global Mean
# 74.8 new headline Year,Global Mean in 74_GISS_2026_04.csv
# 74.9 edit load74_gis_T(): return pd.read_csv("read_csv/74_GISS_2026_04.csv")
# 74.10      plotting.py line 1567 ax1.plot(data['Global Mean']["Year"], data['Global Mean']["Global Mean"]+0.3, '-',
# 74.14 plot the GIS data plotting.py line 1567
#
#
# best read_csv/_74_Global Meanerature.csv
# 74.old # https://data.giss.nasa.gov/gistemp/ 
# 74.old # 74.old # https://data.giss.nasa.gov/gistemp/gmsta/
# 74.old # https://datahub.io/core/global-temp
# 74.old # download GIS_annual.numbers
# 74.old # https://github.com/datasets/global-temp
# 74.old # https://www.columbia.edu/~jeh1/
# 74.old https://www.columbia.edu/~jeh1/Data/Temperature/
# 74.old     landocean_1880_full(1).txt
# 74.old     https://www.columbia.edu/~jeh1/Data/Temperature/#ref1
# df = pd.read_csv("temp/74_GISS_2026_04.csv", comment="#")
# 
# 74.old def load74_gis_T():
# 74.old   return pd.read_csv("read_csv/74_GISS_2026_04.csv")
# 74.old return pd.read_csv("read_csv/_74_Global Meanerature.csv")
#
#
#
#
# 2026.10.22 plots plot74_GIS_T = 2
# 2026.12.03 plots plot74_GIS_T = 2




#########################################################
# 75    linear_41_75 = 3                        #########
#########################################################
#  main.py 173 
#  data['Hansen_75'] = pd.read_csv("temp/75_Hansen_increase_41C.csv",  comment="#")
#
# 2026.10.22 plots   linear_41_75 = 3 # 3 4 5
# 2026.12.04 plots   linear_41_75 = 3 # 3 4 5


#########################################################
# 76   plot76_my_T                              #########
#########################################################
#
# years76 = np.arange(x_frame1_min, x_frame1_max + 1 )
#       T_76values = T_model76(years76)
#       df76 = pd.DataFrame({
#             "Year76":      years76,
#             "Modeled76": T_76values })
# 76.4 plot76_temperature
#      print(df76.head(2))
#      print(T_model76(1950) ,"  1950")  # 0.2
#      print(T_model76(2013) ,"  2013")  # 1.0
#      print(T_model76(2023) ,"  2023")
#      print(T_model76(2026) ,"  2026")  # 1.5
#      print(T_model76(2028) ,"  2028")  # 1.5
#       my76_text="guessed quadratic temperature  my_T   76 "
#       0.39999   1950
#       1.10686   2013
#       1.46726   2023
#       1.58864   2026
#       1.6729600000000002   2028
#           def T_model76(t): # my best try
#               x = t - 2000
#               return 0.00034 * x**2 + 0.0238 * x + 0.74
def T_76(t): # my best try
        x = t - 2000
        return 0.00034 * x**2 + 0.0238 * x + 0.74
#
#
# 2026.10.22 plots plot76_my_T = 3
# 2026.12.07 plots plot76_my_T = 5


#########################################################
# 77   plot_T_77                                #########
#########################################################
#
#       def T_model77_old(t):
#        https://chat.deepseek.com/a/chat/s/d9a11bdb-f2ce-4c34-b14e-492b673e0a4e
#        Define the three points
#       t1, y1 = 1980, 0.5  # 
#               t1, y1 = 1950, 0.2 
#               t2, y2 = 2013, 1.0
#               t3, y3 = 2023, 1.5
#              # Lagrange interpolation
#               term1 = y1 * ((t - t2) * (t - t3)) / ((t1 - t2) * (t1 - t3))
#               term2 = y2 * ((t - t1) * (t - t3)) / ((t2 - t1) * (t2 - t3))
#               term3 = y3 * ((t - t1) * (t - t2)) / ((t3 - t1) * (t3 - t2))
#               return term1 + term2 + term3
#
#         def T_model77(t):
#                t1, y1 = 1950, 0.2 
#                t2, y2 = 2013, 1.0
#                t3, y3 = 2022, 1.5
#                # Lagrange interpolation
#                term1 = y1 * ((t - t2) * (t - t3)) / ((t1 - t2) * (t1 - t3))
#                term2 = y2 * ((t - t1) * (t - t3)) / ((t2 - t1) * (t2 - t3))
#                term3 = y3 * ((t - t1) * (t - t2)) / ((t3 - t1) * (t3 - t2))
#                return term1 + term2 + term3
#
def T_77(t):
        # https://chat.deepseek.com/a/chat/s/d9a11bdb-f2ce-4c34-b14e-492b673e0a4e
        # Define the three points
        #t1, y1 = 1980, 0.5  # 
        t1, y1 = 1950, 0.2 
        t2, y2 = 2013, 1.0
        t3, y3 = 2022, 1.5
        # Lagrange interpolation
        term1 = y1 * ((t - t2) * (t - t3)) / ((t1 - t2) * (t1 - t3))
        term2 = y2 * ((t - t1) * (t - t3)) / ((t2 - t1) * (t2 - t3))
        term3 = y3 * ((t - t1) * (t - t2)) / ((t3 - t1) * (t3 - t2))
        return term1 + term2 + term3
#
# 2026.10.22 plots   plot_T_77  = 3
# 2026.12.07 plots   plot_T_77 = 5



#########################################################
# 78   plot_T_78  #     Tom Harris              #########
#########################################################
# plot_T_78 = 3 # Tom Harris
#
#        def T_model78(t):
#                 y = 0.0004x2 + 0.0019x + 0.5079 
#                https://substack.com/@drtomharris/note/c-365674298
#                Tom Harris  
#                return 0.0004 * x**2 + 0.0019 * x + 0.5079
#            x = t - 1980
#            return 0.0004 * x**2 + 0.0019 * x + 0.5079
def T_78(t):
    x = t - 1980
    return 0.0004 * x**2 + 0.0019 * x + 0.5079
#
# 2026.10.22 plots   plot_T_78  = 3 formula  good
# 2026.10.22 plots   plot_T_78  = 4 formula  good
# 2026.10.22 plots   plot_T_78  = 5 formula  good
# github recovery codes 
# github recovery codes 2ffaf-8bace
# github recovery codes 907a1-3bee0
# github recovery codes 8385c-b2a25
# github recovery codes c65a3-6b1a3
# github recovery codes 2b943-69720
# github recovery codes dc7cf-10698
# github recovery codes # github recovery codes 89272-e63ad
# github recovery codes e9db8-f6996
# github recovery codes ceee8-ab558
# github recovery codes 6c8ef-18c87
# github recovery codes 9f382-d1f46
# github recovery codes 098ba-603c0
# github recovery codes 2fc05-cc510
# github recovery codes 42d64-2cb46
# github recovery codes bef76-40245
# github recovery codes e2d71-a6654
# plot_T_78 = 4 # 3 , 4 , 5 Tom Harris
# 2026.12.04  works    plot_T_78 = 4




#########################################################
# 79   era365_79          ##############################
#########################################################
# 79.0 note https://bsky.app/profile/climatecasino.net/post/3mxoo2l7acs26 made a 4 years 
#  running average plot with this path 
# 79.1 browse https://sites.ecmwf.int/data/climatepulse/data/series/era5_daily_series_2t_global.csv
# 79.2 make empty csv file work/empty.csv
# 79.3 open https://sites.ecmwf.int/data/climatepulse/data/series/era5_daily_series_2t_global.csv
# 79.4 select all and copy
# 79.5 in csv file work/_era5_empty.csv paste all
# 79.6a save as work/_79_era5_daily_series_2026_10_13.csv and delete the first lines with #
# 79.6b save as work/79_era5_daily_series_2026_10_30.csv and delete the first lines with #
#       the columns are date,2t,clim_91-20,ano_91-20,status
# 79.7 the column ano_91-20 are the temperature data 
# 79.8 in config.py declare   era365_79 = 48
# 79.10 the main.py part lin2 266
# 79.15  call data_processing_create68_running_average for global era5 temperature from main
# 79.17 DP read work/_79_era5_daily_series_2026_10_13.csv data-frame
# 79.33 data_processing.py end line 507 (end perform averaging for era365_79 )
# 79.39 main.py line 377 read  work/_79_out.csv into  'era_79'
# 79.44 plotting.py line 1044 plot era_79 data
#
#  https://pulse.climate.copernicus.eu/
#  https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels?tab=download
#  https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels?tab=download
#  https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels
#        https://earthkit.ecmwf.int/
#
# 2026.10.20 works with era365_79 = 1095 # 1461, 1095, 720, 365, 24  
# 2026.10.31 works with era365_79 = 1461 and line5_era365 = 79
# 2026.11.01 works with era365_79 = 1461 and line5_era365 = 79





###############################################################
# 200     frame2 = 2         #########                #########
###############################################################
# frame2 = 2 # 2=new figure with era5 temperature and quadratic curve
#
# frame2.1 main.py line 606 call eres_era5_frame2()
# frame2.2 main.py line 422 eres_era5_frame2
#
# 2026.11.01 a second figure is made with:  plot200 = 2




###############################################################
# 303      plot200   make a new figure  as AI coded   #########
###############################################################
#
# https://justdean.substack.com/p/the-paper-goes-to-review
#
# 303.2 download deposit_v5.zip from 
#       https://zenodo.org/records/22837428
# 
# 303.4 new folder /Users/thomasboettcher/Documents/Python/5_CO2_EEI_T/Rovang
# 303.5 unzip deposit_v5.zip into Rovang
# 303.6 run Rovang_figure_1.py to produce Rovang_figure01.png
# 303.7 run Rovang_figure_1.py with plot210 = 3 to produce Rovang_figure01.png
# 303.8 Dean Rovang https://bsky.app/profile/deanrovang.bsky.social/post/3mwaxrljqss2y 
#       https://essopenarchive.org/doi/pdf/10.22541/essoar.15007921/v5?download=true?redirectToLatest=false
# 303.9      # for figure210 = 3 keep the x axis logarithmic and plot in Rovang_figure_1.png
# 303.10     # for figure210 = 4 make no logarthmic x axis and plot in Rovang_figure_2.png
#  https://www.science.org/doi/10.1126/science.adk3705?referrer=https%3A%2F%2Fwww.google.com%2F
#
#
# frame3 = 0 # 3 , 4 
# for frame3 = 3 keep the x axis logarithmic and plot in Rovang_figure_1.png
# for frame3 = 4 make linear x axis and plot in Rovang_figure_2.png
def frame3_log():
    """Create and save Rovang Figure 1."""
    from Rovang.Rovang import frame3_log_Rovang as create_figure

    return create_figure()


def frame3_lin():
    """Create and save the linear-x Rovang Figure 2."""
    # from Rovang.Rovang_figure_1 import Rovang_figure_2 as create_figure
    from Rovang.Rovang import frame3_lin_Rovang as create_figure

    return create_figure()


###############################################################
# 404   frame4 = 48   make a new frame4        #########
###############################################################
#
#   frame4 = 12 = 1 years moving average
#   frame4 = 24 = 2 years moving average
#   frame4 = 36 = 3 years moving average
#   frame4 = 48 = 4 years moving average

#
#  Aug.26 data frame4 quadratic fit: EEI = 0.000859832(year - 2005)^2 +0.029327812(year - 2005) +0.474645167 W/m²; R² = 0.959348
#  Aug.26 data frame4 linear fit: EEI = 0.047882325(year - 2005) +0.408183537 W/m²; R² = 0.949764
#
#  Sep.26 data frame4 quadratic fit: EEI = 0.001162255(year - 2000)^2 +0.009909988(year - 2000) +0.436661712 W/m²; R² = 0.960761
#  Sep.26 data frame4 linear fit: EEI = 0.041092612(year - 2000) +0.295952384 W/m²; R² = 0.925869
#
#
# frame4 = 48 # 12, 24, 36 , 48  96    48=create quadratic-fit figure for matching play_61_EEI
#
# 404.20 run with frame4 = 48 
# 404.21 the file  work/file404_48Month.csv is created by ceres_eei_frame4()
# 404.22       3.843055830 W/m²  quadratic value for 2050
# 404.23       2.352295190 W/m²  linear    value for 2050
# 404.24
# 404.2
#




###############################################################
# 505    frame5 = 1461  #  365, 720, 1095, 1461,  
###############################################################
# frame5 = 1461  #  365, 720, 1095, 1461,  24  1826 3650  # https://sites.ecmwf.int/data/climatepulse/data/series/era5_daily_series_2t_global.csv
# frame5_offset = 0.90 # 0.91 ClimateCasino 0.90 Zeke, Rahmstorf..Niko Freudsheim apply its 0.88 °C offset.
# frame5_days_linear_fit = 720 # 10 years 3652, 1461, 1095, 720, 365,   1826
# frame_save = 5 # 0=no save 2=save png desktop    20 save all
# figure_number = 6 # write figure 6 
#
# main_save_file( fig , dir1 , filename )      /Desktop/save
# main_save_csv( output_data,dir1,filename):   /Desktop/save
#



###############################################################
# 504    frame6     0    1   #########
###############################################################
# frame6 = 0 #   5  1=create ERA5 trailing 365-day temperature figure
# frame6_days_linear_fit = 350 # use 30 days for quadratic fit
# figure_number = 6 # write figure 6 
# frame_save = 5 # 0=no save 2=save png desktop 3 save csv desktop  20 save all
#
# main_save_file( fig , dir1 , filename )      /Desktop/save
#            no main_save_csv
# https://climate.copernicus.eu/global-climate-highlights-2024 gives values:
# 15.10ºC  +0.72ºC   (+1.60ºC vs pre-industrial) 1.6-0.72 = 0.88 frame5_offset = 0.88 
# 1.472  2025-12-31  
# 1.598  2024-12-31  frame5_offset = 0.88
# 1.484  2023-12-31  
# in era5_daily_series_2t_global.csv  entries are:
# 2026.909589,2026-11-28,14.378000,12.989000,1.389000,1.579929,1.478743,1.559354
#             2026-11-28 1.389 + 0.88 = 2.269 °C
#             2026-11-28 1.389 + 0.91 = 2.299 °C = 2.3 °C
# with frame5_offset = 0.91 the record temperature is correct  2026-11-28 is 2.299 °C = 2.3 °C
# with frame5_offset = 0.88 the year 2024 value is correct. 2024-12-31 value is +0.72ºC +0.88 = 1.60ºC

"""



month,month_name,era5_applied_offset_c,three_dataset_mean_c
1,January,0.92,0.91
2,February,0.95,0.95
3,March,0.96,0.98
4,April,0.93,0.94
5,May,0.88,0.88
6,June,0.83,0.83
7,July,0.80,0.80
8,August,0.80,0.80
9,September,0.83,0.82
10,October,0.86,0.86
11,November,0.89,0.90
12,December,0.91,0.92


• copernicus_monthly_offset_C: Der offizielle monatliche Offset von Copernicus (
        von 0,80 °C im Juli/August bis 0,96 °C im Januar/Februar).
• daily_interpolated_offset_C: Ein über die Monatsmitten hinweg geglätteter Tages-Offset ohne harte Stufensprünge an den Monatswechseln (inklusive Mittelwertbildung am 29. Februar gemäß Copernicus-Methodik).
• copernicus_annual_offset_C: Der konstante Jahres-Offset (0,88 °C) als Vergleichswert.

import pandas as pd

era5 = pd.read_csv("era5_daily_1991_2020.csv", comment="#")
offsets = pd.read_csv("copernicus_era5_seasonal_offsets_1850_1900.csv")

era5["Date"] = pd.to_datetime(era5.iloc[:, 0])
era5["month_day"] = era5["Date"].dt.strftime("%m-%d")

merged = era5.merge(offsets, on="month_day", how="left")
merged["Anomaly_1850_1900_seasonal"] = (merged["Anomaly"] + merged["daily_interpolated_offset_C"]).round(4)

merged.to_csv("era5_daily_1850_1900_final.csv", index=False)








The ocean stores 90% of Energy entering the earth system.
The Ocean Heating Rate for the last 150 years is assessed.
In 150 years 770ZJ Energy is accumulated in the Ocean.
The 2026/2027 El Niño transfers some energy from ocean to atmosphere. 
@taoistattack shared ocean data 
The ocean accumulates heat since 1874.
The ocean heating rate 1874-1932  was 0.09 W/m².
The ocean heating rate 1932–1962  was 0.40 W/m².
The ocean heating rate 1962-1979  was 0.09 W/m².
The ocean heating rate 1979–1998  was 0.40 W/m².
The ocean heating rate 1998–2015  was 0.63 W/m².
https://essd.copernicus.org/articles/18/8693/2026/
https://substack.com/@taoistattack/note/c-399041479

2 W/m² over 10 years warms 0.5°C







play_67_albedo      = 48 


--problem 65 wartet auf _CERES_raw.csv
play_65_ASR         = 48  wellig liest 
df65a = create67_running_average( 'work/_CERES_raw.csv', 
                                         'work/_CERES_65_ASR.csv',


dp 243              def create67_running_average(input_csv,  # 'work/_66b_OLR_raw.csv'  _CERES_raw.csv
                             output_csv, # 'work/_66c_OLR.csv',     _CERES_65_ASR.csv
                             column_read,             #  column_name='ASR'
                             column_average,          #  column_name='ASR_average'
                             window_months, 
                             min_periods=None, 
                             center=True, 
                             keep_original=True,
                             # column_name='ASR48'   # not used if main has different parameter
                             ):                            


ceres 400
  # part 66.35  CERES.csv (perform averaging for ASR)
  393:        df67c = create67_running_average( 'work/_CERES_raw.csv', 
  394                                           'work/_CERES_ASR.csv',                            

update
temp_era5_frame5()
to read the values of
https://sites.ecmwf.int/data/climatepulse/data/series/era5_daily_series_2t_global.csv
and perform averaging for frame5 = 1461 rows
and perform linear and quadratic fit
and write temp/era5.csv with columns digital_date, date,2t,clim_91-20,ano_91-20,linear_fit,quadratic_fit
and plot the x range x_frame1_min = 2000  to x_frame1_max = 2050  
and write the date of the last entry below the plot "last era5 date = 2026-11-23"
 

update
temp_era5_frame5()
to write the quadratic formula inside the plot in purple
and change the dotted quadratic line to dashed purple
and print the quadratic formula

update
temp_era5_frame5()
to write the quadratic formula inside the plot in a purple box below "Linear fit (through 2050)"

update
temp_era5_frame5()
to write the linear formula inside the plot in a green box below "Linear fit (through 2050)"
and print the linear formula

update
output_csv = "temp/era5.csv"
with a new column T_average
which is the moving average 1461 (  rolling_rows = frame5 )

update
temp_era5_frame5()
the red curve labeled ERA5 1461-row.. shall plot all data - including 2026
the red curve labeled ERA5 1461-row.. shall be the contens of the column T_average


update
temp_era5_frame5()
the red curve labeled ERA5 1461-row.. shall be the rolling_rows average of the column "ano_91-20"
the column T_average shall be the rolling_rows average of the column "ano_91-20"

update
temp_era5_frame5()
use backward_average
 # 404.140 backward_average is the normal average
    backward_average = source_values.rolling(
        window=window_months, min_periods=window_months
    ).mean()

update
temp_era5_frame5()
add frame5_offset = 0.88 to the red curve labeled ERA5 1461-row.. 
add frame5_offset to the column T_average

update
temp_era5_frame5()
make minor lines every 0.1°C parallel to x axis inside the plot area
make major lines every 0.5°C  parallel to x axis inside the plot area
make major lines every 5 years  parallel to Y axis inside the plot area


update
temp_era5_frame5()
make a minor grid-net with long lines every 0.1°C parallel to x axis 
make a major grid-net with long lines every 0.5°C parallel to x axis 
make a minor grid-net with long lines every 5 years parallel to y axis 

update
temp_era5_frame5()
make a minor grid-net mor bl

move the headline more to the left and insert 10 space before the headline and 10 space between headline and plot
 # 500.140 print the headline 
    ax.set_title(
        f"Figure 505: ERA5 temperature average and linear and quadratic trends {rolling_rows}",
        loc="left",
        fontsize=20,
    )

update
temp_era5_frame5()
calculate the average temperature of the last 10 days
in a variable temp_last_10_days
print the variable    

update
temp_era5_frame5()
calculate the year  the quadratic fit passes 2°C
in a variable 
year_pass_2C_quadratic
and print year_pass_2C_quadratic 

update
temp_era5_frame5()
calculate the year  the quadratic fit passes 1.7°C
in a variable 
year_pass_1C7_quadratic
and print year_pass_1C7_quadratic 

update
temp_era5_frame5()
calculate the year  the quadratic fit passes 2.5°C
in a variable 
year_pass_2C5_quadratic
and print year_pass_2C5_quadratic

update
temp_era5_frame5()
the new variable
frame5_days_linear_fit = 3652
shall be used to calculate linear fit2 calculated from 
frame5_days_linear_fit rows.
The result shall be plotted in dotted orange and printed

update
temp_era5_frame5()
the calculated linear fit2 formula shall be printed inside the plott field in a orange box.

update
temp_era5_frame5()
calculate the year the linear fit2  passes 2°C
in a variable 
year_pass_2C_linear2
and print year_pass_2C_linear2

update
temp_era5_frame5()
calculate the year the linear fit -in green color-  passes 2°C
in a variable 
year_pass_2C_linear
and print year_pass_2C_linear

update
temp_era5_frame5()
instead of using "(year - 1950)"
use "year"
in all formulas

update
temp_era5_frame5()
calculate the decadial temperature change 
useing the calculated linear fit2 formula
and store in the new variable
temp_linear2_decade
and print

update
temp_era5_frame5()
scale the y axis with:
y_505min = 0 # manimum 0°C
y_505max = 4 # maximum 4°C



create a new figure 
temp_500_days_frame6()

x axis shall be the date, having 500 days.
(X=1) starting date shall be latest_era5_date - 1 year = 2025-11-25
(X=365) latest date shall be latest_era5_date = 2026-11-25
(X=500) shall be latest_era5_date + 135 days

y axis is scaled with ax.set_ylim(y_505min, y_505max)
for X=365 the 2026-11-25 value "Average temperature of the last 365 days: 1.564 °C" shall be used.
for X=364 the 2026-11-24 value "Average temperature of the last 365 days: 1.563 °C" shall be used.
for X=363 the 2026-11-23 value "Average temperature of the last 365 days shall be used.
for X=362 the 2026-11-22 value "Average temperature of the last 365 days shall be used.
..
for X=1 the 2025-11-25 value "Average temperature of the last 365 days shall be used.

from the last printous:
ERA5 source date: 2026-11-25
Average temperature of the last 365 days: 1.564 °C
ERA5 source date: 2026-11-24
Average temperature of the last 365 days: 1.563 °C

update
temp_500_days_frame6()
and add a linear fit in dotted green
and add a quadratic fit in dashed purple
which use the last 30 days.
frame6_days_linear_fit = 30 # use 30 days for quadratic fit

add a text-box for linear fit in green
add a text-box for quadratic fit in purple

update
temp_500_days_frame6()
add two variables and print in the boxes:
temp504_2027_linear
temp504_2027_quadratic

temp504_2027_linear is the calculated temperature for 2026-12-31
temp504_2027_quadratic is the calculated temperature for 2026-12-31

update
temp_500_days_frame6()
make a pink band between 2027-01-01  2027-01-10
add a red box in the upper middle:
red_box = (
        # f"ERA5 Temperature moving average over {frame5} days.\n"
        f"{latest_era5_temp:.3f} °C     on    {latest_era5_date:%Y-%m-%d}        ERA5 data"
        f"\n"
        f"{temp_last_365_days:.3f} °C is the average temperature the last 365 days."
        f"\n"
        f"The red curve below is the {frame5} days moving average."
    )

update
temp_era5_frame5
the value of latest_era5_temp is wrong.

correct is  Average temperature of the last 1 day : 2.159 °C
        1.259000 + 0.9 =  2.159000

wrong is    "Average temperature of the last 1 day : 2.242 °C" in temp_era5_frame5()




update
temp_era5_frame5
Average temperature of the last  30 days: 2.015 °C is wrong.
Average temperature of the last  30 days: 1.99 °C is correct.


correct is  Average temperature of the last 1 day : 2.159 °C
        1.259000 + 0.9 =  2.159000


        
1 day : 2.159 °C -add 0.91 instead of 0.9 =2.17 no bug Average temperature of the last   1 day : 2.169 °C
30 days: 2.005 °C = 1.99 Jacobson 
90 days: 1.838 °C = 1.79
180 days: 1.709 °C = 1.64
365 days: 1.564 °C =1.54 Jacobson        

Last ERA5 source date: 2026-11-25

Average temperature of the last  10 days: 2.124 °C
Average temperature of the last  30 days: 2.015 °C
Average temperature of the last  90 days: 1.848 °C
Average temperature of the last 180 days: 1.719 °C
Average temperature of the last 365 days: 1.574 °C

path2 = f"/Users/thomasboettcher/Desktop/{filename}"
path2 = f"/Users/thomasboettcher/Desktop/{filename}"


python modify:
ax.annotate(
        "Civilization evolved in stable\nclimate up to 1750 280ppm",
        xy=(2,2), xycoords="data",
        xytext=(3, 2), textcoords="data",
        ha="center", va="center", fontsize=12, color="black",
        bbox={"boxstyle": "round,pad=0.9,rounding_size=1.2",
              "facecolor": "white", "edgecolor": c60,
              "linewidth": 3, "alpha": 0.98},
        arrowprops={"arrowstyle": "->", "color": c60, "lw": 3},
        zorder=10,
    )

is x axis is a date like pd.Timestamp("2027-01-01"),


ax.annotate(
    "Civilization evolved in stable\nclimate up to 1750 280ppm",
    xy=(pd.Timestamp("2027-01-01"), 2), xycoords="data",
    xytext=(pd.Timestamp("2032-01-01"), 2), textcoords="data",
    ha="center", va="center", fontsize=12, color="black",
    bbox={"boxstyle": "round,pad=0.9,rounding_size=1.2",
          "facecolor": "white", "edgecolor": c60,
          "linewidth": 3, "alpha": 0.98},
    arrowprops={"arrowstyle": "->", "color": c60, "lw": 3},
    zorder=10,
)

make a textbox with text "year 2027" with an arrow pointing to 2027-01-01


update
temp_era5_frame5
to plot the last 14 temeratures in the plot as red dots with a legend "temperatre the last 14 days"
and print the values of the last 14 day each in a row

update
temp_era5_frame5
write the text in pink with texsize 18
 "2.29°C record 2026-11-28"


2026-11-17: 1.980 °C
2026-11-18: 2.012 °C
2026-11-19: 2.070 °C
2026-11-20: 2.138 °C
2026-11-21: 2.180 °C
2026-11-22: 2.242 °C
2026-11-23: 2.252 °C
2026-11-24: 2.204 °C
2026-11-25: 2.173 °C
2026-11-26: 2.205 °C
2026-11-27: 2.286 °C
2026-11-28: 2.295 °C



main_save_file

main_main_save_file

modify 
temp_500_days_frame6():
for row in last_40_days.itertuples(index=False):
           print(f"{row.date:%Y-%m-%d}: {row.temperature:.3f} °C")

to print the last 30 days and add print the temperature 365 days ago using  last_400_days

temp_500_days_frame6():
make a for i=10 to i=20 loop out of this:
for row in last_30_days.itertuples(index=False):
           print(f"{row.date:%Y-%m-%d}: {row.temperature:.3f} °C")

which era4 temperature data  


use the code of
temp_500_days_frame6():
and make a new frame7
with 01-01 January to 31-12 December as x axis 365days
and draw the year 2024 in blue
and the year 2026 in red
scale the y axis, the tmeperature anomaly from 0 to 2.2°C

modify
temp_era5_frame7
and calculate the sum of the difference between 2026 and 2024 for each day and plot the sum of the difference in green as a new curve in the plot with 
scale the sum from -5 to 35
           

modify
temp_era5_frame7()
instead of a constant offset
# frame7.100 add 0.88°C     
data["temperature"] = data["ano_91-20"] + frame5_offset
make a new function for the daily offset
daily_offsets = (
       0.88
       + 0.05 * np.sin(2 * np.pi * (n - 0.5) / 365.0)
      + 0.07 * np.cos(2 * np.pi * (n - 0.5) / 365.0)    )
data["temperature"] = data["ano_91-20"] + daily_offsets


thomasboettcher@MacBookAir 5_CO2_EEI_T % /usr/local/bin/python3 /Users/thomasboettcher/Documents/Python/5_CO2_EEI_T/main.py
temp_era5_frame6: plot_start_date = 2023-12-12
temp_era5_frame6: plot_start_date = 2023-10-13
temp_era5_frame6: plot_end_date = 2027-02-10
ERA5 source date: 2026-12-12; Average temperature of the last 365 days: 1.571 °C

2024-12-13: 1.6 °C           470:  year 2024
2024-12-14: 1.6 °C           471:  year 2024
2024-12-15: 1.6 °C           472:  year 2024
2024-12-16: 1.6 °C           473:  year 2024
2024-12-17: 1.6 °C           474:  year 2024
2024-12-18: 1.5 °C           475:  year 2024
2024-12-19: 1.5 °C           476:  year 2024
2024-12-20: 1.4 °C           477:  year 2024
2024-12-21: 1.4 °C           478:  year 2024
2024-12-22: 1.5 °C           479:  year 2024
31000 temp 1.615
 1.615    
 1.472  2025-12-31  
 1.598  2024-12-31  
2026-12-12: 1.770 °C adding 0.88°C to ano_91-20 era5 column:
Average temperature of the last  10 days: 1.848 °C
Average temperature of the last  30 days: 2.019 °C
Average temperature of the last  90 days: 1.863 °C
Average temperature of the last 180 days: 1.739 °C
Average temperature of the last 365 days: 1.571 °C
2026-01-03: 1.52°C    year24 1.6°C  delta 0.041,  summed=0.04  0.1123 mK
2026-01-04: 1.48°C    year24 1.5°C  delta 0.061,  summed=0.10  0.2795 mK
2026-01-05: 1.51°C    year24 1.5°C  delta 0.013,  summed=0.11  0.3151 mK
2026-01-06: 1.59°C    year24 1.5°C  delta -0.141,  summed=-0.03  -0.0712 mK
2026-01-07: 1.62°C    year24 1.5°C  delta -0.164,  summed=-0.19  -0.5205 mK
2026-01-08: 1.53°C    year24 1.5°C  delta -0.026,  summed=-0.22  -0.5918 mK
2026-01-09: 1.43°C    year24 1.5°C  delta 0.057,  summed=-0.16  -0.4356 mK
2026-01-10: 1.39°C    year24 1.4°C  delta 0.049,  summed=-0.11  -0.3014 mK
2026-01-11: 1.38°C    year24 1.4°C  delta 0.002,  summed=-0.11  -0.2959 mK
2026-01-12: 1.41°C    year24 1.4°C  delta -0.043,  summed=-0.15  -0.4137 mK
2026-01-13: 1.50°C    year24 1.4°C  delta -0.089,  summed=-0.24  -0.6575 mK
2026-01-14: 1.47°C    year24 1.5°C  delta -0.014,  summed=-0.25  -0.6959 mK
2026-01-15: 1.44°C    year24 1.5°C  delta 0.049,  summed=-0.21  -0.5616 mK
2026-01-16: 1.32°C    year24 1.5°C  delta 0.187,  summed=-0.02  -0.0493 mK
2026-01-17: 1.28°C    year24 1.6°C  delta 0.319,  summed=0.30  0.8247 mK
2026-01-18: 1.30°C    year24 1.6°C  delta 0.322,  summed=0.62  1.7068 mK
2026-01-19: 1.27°C    year24 1.6°C  delta 0.295,  summed=0.92  2.5151 mK
2026-01-20: 1.24°C    year24 1.5°C  delta 0.300,  summed=1.22  3.3370 mK
2026-01-21: 1.19°C    year24 1.6°C  delta 0.399,  summed=1.62  4.4301 mK
2026-01-22: 1.16°C    year24 1.6°C  delta 0.443,  summed=2.06  5.6438 mK
2026-01-23: 1.20°C    year24 1.6°C  delta 0.413,  summed=2.47  6.7753 mK
2026-01-24: 1.21°C    year24 1.6°C  delta 0.415,  summed=2.89  7.9123 mK
2026-01-25: 1.22°C    year24 1.6°C  delta 0.420,  summed=3.31  9.0630 mK
2026-01-26: 1.27°C    year24 1.7°C  delta 0.426,  summed=3.73  10.2301 mK
2026-01-27: 1.33°C    year24 1.7°C  delta 0.407,  summed=4.14  11.3452 mK
2026-01-28: 1.39°C    year24 1.7°C  delta 0.351,  summed=4.49  12.3068 mK
2026-01-29: 1.47°C    year24 1.8°C  delta 0.341,  summed=4.83  13.2411 mK
2026-01-30: 1.51°C    year24 1.8°C  delta 0.331,  summed=5.16  14.1479 mK
2026-01-31: 1.50°C    year24 1.8°C  delta 0.342,  summed=5.51  15.0849 mK
2026-02-01: 1.47°C    year24 1.8°C  delta 0.365,  summed=5.87  16.0849 mK
2026-02-02: 1.52°C    year24 1.8°C  delta 0.292,  summed=6.16  16.8849 mK
2026-02-03: 1.54°C    year24 1.8°C  delta 0.263,  summed=6.43  17.6055 mK
2026-02-04: 1.56°C    year24 1.8°C  delta 0.224,  summed=6.65  18.2192 mK
2026-02-05: 1.54°C    year24 1.8°C  delta 0.298,  summed=6.95  19.0356 mK
2026-02-06: 1.52°C    year24 1.9°C  delta 0.344,  summed=7.29  19.9781 mK
2026-02-07: 1.51°C    year24 1.9°C  delta 0.420,  summed=7.71  21.1288 mK
2026-02-08: 1.51°C    year24 1.9°C  delta 0.434,  summed=8.15  22.3178 mK
2026-02-09: 1.52°C    year24 1.9°C  delta 0.403,  summed=8.55  23.4219 mK
2026-02-10: 1.56°C    year24 1.9°C  delta 0.356,  summed=8.90  24.3973 mK
2026-02-11: 1.61°C    year24 1.9°C  delta 0.290,  summed=9.20  25.1918 mK
2026-02-12: 1.59°C    year24 1.8°C  delta 0.248,  summed=9.44  25.8712 mK
2026-02-13: 1.57°C    year24 1.8°C  delta 0.185,  summed=9.63  26.3781 mK
2026-02-14: 1.52°C    year24 1.6°C  delta 0.124,  summed=9.75  26.7178 mK
2026-02-15: 1.50°C    year24 1.6°C  delta 0.094,  summed=9.85  26.9753 mK
2026-02-16: 1.47°C    year24 1.6°C  delta 0.103,  summed=9.95  27.2575 mK
2026-02-17: 1.45°C    year24 1.5°C  delta 0.070,  summed=10.02  27.4493 mK
2026-02-18: 1.40°C    year24 1.5°C  delta 0.083,  summed=10.10  27.6767 mK
2026-02-19: 1.42°C    year24 1.5°C  delta 0.053,  summed=10.16  27.8219 mK
2026-02-20: 1.41°C    year24 1.5°C  delta 0.100,  summed=10.26  28.0959 mK
2026-02-21: 1.34°C    year24 1.6°C  delta 0.242,  summed=10.50  28.7589 mK
2026-02-22: 1.19°C    year24 1.6°C  delta 0.402,  summed=10.90  29.8603 mK
2026-02-23: 1.06°C    year24 1.5°C  delta 0.452,  summed=11.35  31.0986 mK
2026-02-24: 1.10°C    year24 1.5°C  delta 0.398,  summed=11.75  32.1890 mK
2026-02-25: 1.12°C    year24 1.5°C  delta 0.416,  summed=12.16  33.3288 mK
2026-02-26: 1.19°C    year24 1.5°C  delta 0.336,  summed=12.50  34.2493 mK
2026-02-27: 1.25°C    year24 1.5°C  delta 0.219,  summed=12.72  34.8493 mK
2026-02-28: 1.21°C    year24 1.4°C  delta 0.172,  summed=12.89  35.3205 mK
2026-03-01: 1.17°C    year24 1.4°C  delta 0.208,  summed=13.10  35.8904 mK
2026-03-02: 1.17°C    year24 1.5°C  delta 0.322,  summed=13.42  36.7726 mK
2026-03-03: 1.23°C    year24 1.6°C  delta 0.328,  summed=13.75  37.6712 mK
2026-03-04: 1.30°C    year24 1.6°C  delta 0.288,  summed=14.04  38.4603 mK
2026-03-05: 1.31°C    year24 1.6°C  delta 0.293,  summed=14.33  39.2630 mK
2026-03-06: 1.34°C    year24 1.6°C  delta 0.271,  summed=14.60  40.0055 mK
2026-03-07: 1.45°C    year24 1.6°C  delta 0.138,  summed=14.74  40.3836 mK
2026-03-08: 1.51°C    year24 1.6°C  delta 0.051,  summed=14.79  40.5233 mK
2026-03-09: 1.47°C    year24 1.6°C  delta 0.112,  summed=14.90  40.8301 mK
2026-03-10: 1.44°C    year24 1.6°C  delta 0.195,  summed=15.10  41.3644 mK
2026-03-11: 1.46°C    year24 1.7°C  delta 0.250,  summed=15.35  42.0493 mK
2026-03-12: 1.45°C    year24 1.8°C  delta 0.334,  summed=15.68  42.9644 mK
2026-03-13: 1.38°C    year24 1.9°C  delta 0.467,  summed=16.15  44.2438 mK
2026-03-14: 1.39°C    year24 1.9°C  delta 0.504,  summed=16.65  45.6247 mK
2026-03-15: 1.33°C    year24 1.9°C  delta 0.535,  summed=17.19  47.0904 mK
2026-03-16: 1.25°C    year24 1.8°C  delta 0.550,  summed=17.74  48.5973 mK
2026-03-17: 1.19°C    year24 1.7°C  delta 0.551,  summed=18.29  50.1068 mK
2026-03-18: 1.24°C    year24 1.7°C  delta 0.492,  summed=18.78  51.4548 mK
2026-03-19: 1.37°C    year24 1.7°C  delta 0.328,  summed=19.11  52.3534 mK
2026-03-20: 1.49°C    year24 1.6°C  delta 0.124,  summed=19.23  52.6932 mK
2026-03-21: 1.57°C    year24 1.6°C  delta 0.014,  summed=19.25  52.7315 mK
2026-03-22: 1.58°C    year24 1.5°C  delta -0.074,  summed=19.17  52.5288 mK
2026-03-23: 1.53°C    year24 1.4°C  delta -0.128,  summed=19.05  52.1781 mK
2026-03-24: 1.51°C    year24 1.4°C  delta -0.155,  summed=18.89  51.7534 mK
2026-03-25: 1.51°C    year24 1.4°C  delta -0.117,  summed=18.77  51.4329 mK
2026-03-26: 1.50°C    year24 1.4°C  delta -0.102,  summed=18.67  51.1534 mK
2026-03-27: 1.48°C    year24 1.5°C  delta -0.021,  summed=18.65  51.0959 mK
2026-03-28: 1.48°C    year24 1.6°C  delta 0.095,  summed=18.74  51.3562 mK
2026-03-29: 1.57°C    year24 1.6°C  delta 0.073,  summed=18.82  51.5562 mK
2026-03-30: 1.60°C    year24 1.7°C  delta 0.057,  summed=18.87  51.7123 mK
2026-03-31: 1.56°C    year24 1.7°C  delta 0.123,  summed=19.00  52.0493 mK
2026-04-01: 1.54°C    year24 1.7°C  delta 0.190,  summed=19.19  52.5699 mK
2026-04-02: 1.56°C    year24 1.7°C  delta 0.165,  summed=19.35  53.0219 mK
2026-04-03: 1.58°C    year24 1.7°C  delta 0.100,  summed=19.45  53.2959 mK
2026-04-04: 1.57°C    year24 1.6°C  delta 0.016,  summed=19.47  53.3397 mK
2026-04-05: 1.51°C    year24 1.5°C  delta 0.027,  summed=19.50  53.4137 mK
2026-04-06: 1.49°C    year24 1.5°C  delta 0.023,  summed=19.52  53.4767 mK
2026-04-07: 1.45°C    year24 1.5°C  delta 0.060,  summed=19.58  53.6411 mK
2026-04-08: 1.45°C    year24 1.6°C  delta 0.136,  summed=19.71  54.0137 mK
2026-04-09: 1.47°C    year24 1.6°C  delta 0.115,  summed=19.83  54.3288 mK
2026-04-10: 1.48°C    year24 1.5°C  delta 0.066,  summed=19.90  54.5096 mK
2026-04-11: 1.50°C    year24 1.5°C  delta 0.041,  summed=19.94  54.6219 mK
2026-04-12: 1.44°C    year24 1.6°C  delta 0.142,  summed=20.08  55.0110 mK
2026-04-13: 1.44°C    year24 1.6°C  delta 0.157,  summed=20.24  55.4411 mK
2026-04-14: 1.46°C    year24 1.7°C  delta 0.214,  summed=20.45  56.0274 mK
2026-04-15: 1.38°C    year24 1.7°C  delta 0.329,  summed=20.78  56.9288 mK
2026-04-16: 1.32°C    year24 1.7°C  delta 0.337,  summed=21.12  57.8521 mK
2026-04-17: 1.32°C    year24 1.6°C  delta 0.287,  summed=21.40  58.6384 mK
2026-04-18: 1.29°C    year24 1.6°C  delta 0.274,  summed=21.68  59.3890 mK
2026-04-19: 1.23°C    year24 1.5°C  delta 0.272,  summed=21.95  60.1342 mK
2026-04-20: 1.25°C    year24 1.5°C  delta 0.231,  summed=22.18  60.7671 mK
2026-04-21: 1.27°C    year24 1.5°C  delta 0.196,  summed=22.38  61.3041 mK
2026-04-22: 1.35°C    year24 1.5°C  delta 0.115,  summed=22.49  61.6192 mK
2026-04-23: 1.35°C    year24 1.5°C  delta 0.149,  summed=22.64  62.0274 mK
2026-04-24: 1.34°C    year24 1.5°C  delta 0.166,  summed=22.81  62.4822 mK
2026-04-25: 1.36°C    year24 1.5°C  delta 0.139,  summed=22.94  62.8630 mK
2026-04-26: 1.36°C    year24 1.4°C  delta 0.067,  summed=23.01  63.0466 mK
2026-04-27: 1.34°C    year24 1.4°C  delta 0.046,  summed=23.06  63.1726 mK
2026-04-28: 1.31°C    year24 1.4°C  delta 0.058,  summed=23.12  63.3315 mK
2026-04-29: 1.33°C    year24 1.5°C  delta 0.116,  summed=23.23  63.6493 mK
2026-04-30: 1.32°C    year24 1.5°C  delta 0.163,  summed=23.39  64.0959 mK
2026-05-01: 1.32°C    year24 1.5°C  delta 0.190,  summed=23.58  64.6164 mK
2026-05-02: 1.35°C    year24 1.5°C  delta 0.106,  summed=23.69  64.9068 mK
2026-05-03: 1.38°C    year24 1.5°C  delta 0.111,  summed=23.80  65.2110 mK
2026-05-04: 1.43°C    year24 1.5°C  delta 0.109,  summed=23.91  65.5096 mK
2026-05-05: 1.46°C    year24 1.6°C  delta 0.125,  summed=24.04  65.8521 mK
2026-05-06: 1.47°C    year24 1.6°C  delta 0.161,  summed=24.20  66.2932 mK
2026-05-07: 1.48°C    year24 1.7°C  delta 0.168,  summed=24.36  66.7534 mK
2026-05-08: 1.46°C    year24 1.6°C  delta 0.141,  summed=24.51  67.1397 mK
2026-05-09: 1.47°C    year24 1.5°C  delta 0.005,  summed=24.51  67.1534 mK
2026-05-10: 1.46°C    year24 1.5°C  delta -0.003,  summed=24.51  67.1452 mK
2026-05-11: 1.49°C    year24 1.5°C  delta -0.004,  summed=24.50  67.1342 mK
2026-05-12: 1.55°C    year24 1.5°C  delta -0.044,  summed=24.46  67.0137 mK
2026-05-13: 1.61°C    year24 1.5°C  delta -0.119,  summed=24.34  66.6877 mK
2026-05-14: 1.59°C    year24 1.5°C  delta -0.123,  summed=24.22  66.3507 mK
2026-05-15: 1.52°C    year24 1.5°C  delta -0.029,  summed=24.19  66.2712 mK
2026-05-16: 1.48°C    year24 1.5°C  delta 0.028,  summed=24.22  66.3479 mK
2026-05-17: 1.46°C    year24 1.5°C  delta 0.039,  summed=24.26  66.4548 mK
2026-05-18: 1.41°C    year24 1.5°C  delta 0.062,  summed=24.32  66.6247 mK
2026-05-19: 1.39°C    year24 1.4°C  delta 0.051,  summed=24.37  66.7644 mK
2026-05-20: 1.31°C    year24 1.4°C  delta 0.131,  summed=24.50  67.1233 mK
2026-05-21: 1.27°C    year24 1.5°C  delta 0.218,  summed=24.72  67.7205 mK
2026-05-22: 1.30°C    year24 1.5°C  delta 0.187,  summed=24.90  68.2329 mK
2026-05-23: 1.35°C    year24 1.5°C  delta 0.116,  summed=25.02  68.5507 mK
2026-05-24: 1.38°C    year24 1.5°C  delta 0.074,  summed=25.09  68.7534 mK
2026-05-25: 1.43°C    year24 1.5°C  delta 0.075,  summed=25.17  68.9589 mK
2026-05-26: 1.40°C    year24 1.5°C  delta 0.139,  summed=25.31  69.3397 mK
2026-05-27: 1.39°C    year24 1.6°C  delta 0.217,  summed=25.53  69.9342 mK
2026-05-28: 1.41°C    year24 1.6°C  delta 0.218,  summed=25.74  70.5315 mK
2026-05-29: 1.42°C    year24 1.6°C  delta 0.185,  summed=25.93  71.0384 mK
2026-05-30: 1.38°C    year24 1.6°C  delta 0.254,  summed=26.18  71.7342 mK
2026-05-31: 1.38°C    year24 1.7°C  delta 0.354,  summed=26.54  72.7041 mK
2026-06-01: 1.42°C    year24 1.8°C  delta 0.336,  summed=26.87  73.6247 mK
2026-06-02: 1.45°C    year24 1.7°C  delta 0.232,  summed=27.10  74.2603 mK
2026-06-03: 1.49°C    year24 1.6°C  delta 0.122,  summed=27.23  74.5945 mK
2026-06-04: 1.49°C    year24 1.6°C  delta 0.090,  summed=27.32  74.8411 mK
2026-06-05: 1.48°C    year24 1.6°C  delta 0.107,  summed=27.42  75.1342 mK
2026-06-06: 1.53°C    year24 1.6°C  delta 0.020,  summed=27.44  75.1890 mK
2026-06-07: 1.53°C    year24 1.5°C  delta 0.003,  summed=27.45  75.1973 mK
2026-06-08: 1.53°C    year24 1.6°C  delta 0.043,  summed=27.49  75.3151 mK
2026-06-09: 1.49°C    year24 1.6°C  delta 0.111,  summed=27.60  75.6192 mK
2026-06-10: 1.48°C    year24 1.6°C  delta 0.126,  summed=27.73  75.9644 mK
2026-06-11: 1.50°C    year24 1.6°C  delta 0.134,  summed=27.86  76.3315 mK
2026-06-12: 1.48°C    year24 1.7°C  delta 0.194,  summed=28.05  76.8630 mK
2026-06-13: 1.42°C    year24 1.7°C  delta 0.309,  summed=28.36  77.7096 mK
2026-06-14: 1.34°C    year24 1.7°C  delta 0.366,  summed=28.73  78.7123 mK
2026-06-15: 1.34°C    year24 1.6°C  delta 0.284,  summed=29.01  79.4904 mK
2026-06-16: 1.37°C    year24 1.6°C  delta 0.207,  summed=29.22  80.0575 mK
2026-06-17: 1.38°C    year24 1.6°C  delta 0.201,  summed=29.42  80.6082 mK
2026-06-18: 1.38°C    year24 1.5°C  delta 0.160,  summed=29.58  81.0466 mK
2026-06-19: 1.34°C    year24 1.5°C  delta 0.136,  summed=29.72  81.4192 mK
2026-06-20: 1.35°C    year24 1.4°C  delta 0.076,  summed=29.79  81.6274 mK
2026-06-21: 1.41°C    year24 1.4°C  delta 0.012,  summed=29.81  81.6603 mK
2026-06-22: 1.43°C    year24 1.4°C  delta -0.011,  summed=29.79  81.6301 mK
2026-06-23: 1.36°C    year24 1.4°C  delta 0.081,  summed=29.88  81.8521 mK
2026-06-24: 1.32°C    year24 1.4°C  delta 0.108,  summed=29.98  82.1479 mK
2026-06-25: 1.37°C    year24 1.4°C  delta 0.081,  summed=30.06  82.3699 mK
2026-06-26: 1.45°C    year24 1.5°C  delta 0.042,  summed=30.11  82.4849 mK
2026-06-27: 1.49°C    year24 1.5°C  delta 0.015,  summed=30.12  82.5260 mK
2026-06-28: 1.53°C    year24 1.5°C  delta -0.037,  summed=30.08  82.4247 mK
2026-06-29: 1.52°C    year24 1.5°C  delta -0.026,  summed=30.06  82.3534 mK
2026-06-30: 1.52°C    year24 1.5°C  delta -0.042,  summed=30.02  82.2384 mK
2026-07-01: 1.50°C    year24 1.5°C  delta -0.035,  summed=29.98  82.1425 mK
2026-07-02: 1.50°C    year24 1.4°C  delta -0.081,  summed=29.90  81.9205 mK
2026-07-03: 1.49°C    year24 1.5°C  delta -0.041,  summed=29.86  81.8082 mK
2026-07-04: 1.52°C    year24 1.4°C  delta -0.077,  summed=29.78  81.5973 mK
2026-07-05: 1.58°C    year24 1.4°C  delta -0.146,  summed=29.64  81.1973 mK
2026-07-06: 1.58°C    year24 1.4°C  delta -0.189,  summed=29.45  80.6795 mK
2026-07-07: 1.56°C    year24 1.4°C  delta -0.157,  summed=29.29  80.2493 mK
2026-07-08: 1.59°C    year24 1.5°C  delta -0.126,  summed=29.16  79.9041 mK
2026-07-09: 1.57°C    year24 1.5°C  delta -0.058,  summed=29.11  79.7452 mK
2026-07-10: 1.48°C    year24 1.6°C  delta 0.070,  summed=29.18  79.9370 mK
2026-07-11: 1.45°C    year24 1.5°C  delta 0.099,  summed=29.28  80.2082 mK
2026-07-12: 1.40°C    year24 1.5°C  delta 0.068,  summed=29.34  80.3945 mK
2026-07-13: 1.41°C    year24 1.4°C  delta 0.028,  summed=29.37  80.4712 mK
2026-07-14: 1.44°C    year24 1.4°C  delta -0.032,  summed=29.34  80.3836 mK
2026-07-15: 1.44°C    year24 1.4°C  delta -0.034,  summed=29.31  80.2904 mK
2026-07-16: 1.45°C    year24 1.5°C  delta 0.010,  summed=29.32  80.3178 mK
2026-07-17: 1.45°C    year24 1.5°C  delta 0.101,  summed=29.42  80.5945 mK
2026-07-18: 1.48°C    year24 1.6°C  delta 0.170,  summed=29.59  81.0603 mK
2026-07-19: 1.55°C    year24 1.7°C  delta 0.132,  summed=29.72  81.4219 mK
2026-07-20: 1.65°C    year24 1.7°C  delta 0.020,  summed=29.74  81.4767 mK
2026-07-21: 1.67°C    year24 1.7°C  delta 0.052,  summed=29.79  81.6192 mK
2026-07-22: 1.66°C    year24 1.8°C  delta 0.122,  summed=29.91  81.9534 mK
2026-07-23: 1.65°C    year24 1.8°C  delta 0.131,  summed=30.04  82.3123 mK
2026-07-24: 1.67°C    year24 1.7°C  delta 0.055,  summed=30.10  82.4630 mK
2026-07-25: 1.67°C    year24 1.7°C  delta 0.018,  summed=30.12  82.5123 mK
2026-07-26: 1.67°C    year24 1.7°C  delta 0.013,  summed=30.13  82.5479 mK
2026-07-27: 1.65°C    year24 1.7°C  delta 0.050,  summed=30.18  82.6849 mK
2026-07-28: 1.63°C    year24 1.7°C  delta 0.040,  summed=30.22  82.7945 mK
2026-07-29: 1.59°C    year24 1.6°C  delta 0.041,  summed=30.26  82.9068 mK
2026-07-30: 1.57°C    year24 1.6°C  delta 0.033,  summed=30.29  82.9973 mK
2026-07-31: 1.59°C    year24 1.6°C  delta 0.008,  summed=30.30  83.0192 mK
2026-08-01: 1.59°C    year24 1.6°C  delta 0.018,  summed=30.32  83.0685 mK
2026-08-02: 1.59°C    year24 1.7°C  delta 0.076,  summed=30.40  83.2767 mK
2026-08-03: 1.57°C    year24 1.7°C  delta 0.129,  summed=30.52  83.6301 mK
2026-08-04: 1.55°C    year24 1.7°C  delta 0.125,  summed=30.65  83.9726 mK
2026-08-05: 1.64°C    year24 1.7°C  delta 0.027,  summed=30.68  84.0466 mK
2026-08-06: 1.68°C    year24 1.7°C  delta 0.012,  summed=30.69  84.0795 mK
2026-08-07: 1.68°C    year24 1.7°C  delta 0.002,  summed=30.69  84.0849 mK
2026-08-08: 1.69°C    year24 1.6°C  delta -0.050,  summed=30.64  83.9479 mK
2026-08-09: 1.68°C    year24 1.6°C  delta -0.082,  summed=30.56  83.7233 mK
2026-08-10: 1.65°C    year24 1.5°C  delta -0.109,  summed=30.45  83.4247 mK
2026-08-11: 1.67°C    year24 1.5°C  delta -0.162,  summed=30.29  82.9808 mK
2026-08-12: 1.66°C    year24 1.5°C  delta -0.176,  summed=30.11  82.4986 mK
2026-08-13: 1.73°C    year24 1.4°C  delta -0.282,  summed=29.83  81.7260 mK
2026-08-14: 1.76°C    year24 1.4°C  delta -0.323,  summed=29.51  80.8411 mK
2026-08-15: 1.76°C    year24 1.5°C  delta -0.262,  summed=29.24  80.1233 mK
2026-08-16: 1.75°C    year24 1.6°C  delta -0.177,  summed=29.07  79.6384 mK
2026-08-17: 1.72°C    year24 1.6°C  delta -0.110,  summed=28.96  79.3370 mK
2026-08-18: 1.73°C    year24 1.7°C  delta -0.074,  summed=28.88  79.1342 mK
2026-08-19: 1.77°C    year24 1.7°C  delta -0.083,  summed=28.80  78.9068 mK
2026-08-20: 1.76°C    year24 1.6°C  delta -0.145,  summed=28.66  78.5096 mK
2026-08-21: 1.74°C    year24 1.6°C  delta -0.167,  summed=28.49  78.0521 mK
2026-08-22: 1.75°C    year24 1.5°C  delta -0.200,  summed=28.29  77.5041 mK
2026-08-23: 1.76°C    year24 1.5°C  delta -0.239,  summed=28.05  76.8493 mK
2026-08-24: 1.79°C    year24 1.5°C  delta -0.311,  summed=27.74  75.9973 mK
2026-08-25: 1.85°C    year24 1.4°C  delta -0.399,  summed=27.34  74.9041 mK
2026-08-26: 1.89°C    year24 1.5°C  delta -0.359,  summed=26.98  73.9205 mK
2026-08-27: 1.88°C    year24 1.6°C  delta -0.275,  summed=26.71  73.1671 mK
2026-08-28: 1.84°C    year24 1.7°C  delta -0.172,  summed=26.53  72.6959 mK
2026-08-29: 1.79°C    year24 1.7°C  delta -0.118,  summed=26.42  72.3726 mK
2026-08-30: 1.78°C    year24 1.7°C  delta -0.104,  summed=26.31  72.0877 mK
2026-08-31: 1.82°C    year24 1.7°C  delta -0.156,  summed=26.16  71.6603 mK
2026-09-01: 1.81°C    year24 1.7°C  delta -0.136,  summed=26.02  71.2877 mK
2026-09-02: 1.80°C    year24 1.7°C  delta -0.117,  summed=25.90  70.9671 mK
2026-09-03: 1.80°C    year24 1.6°C  delta -0.151,  summed=25.75  70.5534 mK
2026-09-04: 1.83°C    year24 1.6°C  delta -0.249,  summed=25.50  69.8712 mK
2026-09-05: 1.78°C    year24 1.5°C  delta -0.238,  summed=25.27  69.2192 mK
2026-09-06: 1.71°C    year24 1.5°C  delta -0.171,  summed=25.09  68.7507 mK
2026-09-07: 1.66°C    year24 1.6°C  delta -0.058,  summed=25.04  68.5918 mK
2026-09-08: 1.68°C    year24 1.6°C  delta -0.049,  summed=24.99  68.4575 mK
2026-09-09: 1.66°C    year24 1.6°C  delta -0.031,  summed=24.96  68.3726 mK
2026-09-10: 1.66°C    year24 1.6°C  delta -0.014,  summed=24.94  68.3342 mK
2026-09-11: 1.69°C    year24 1.7°C  delta -0.026,  summed=24.92  68.2630 mK
2026-09-12: 1.66°C    year24 1.6°C  delta -0.030,  summed=24.89  68.1808 mK
2026-09-13: 1.68°C    year24 1.6°C  delta -0.050,  summed=24.84  68.0438 mK
2026-09-14: 1.67°C    year24 1.6°C  delta -0.083,  summed=24.75  67.8164 mK
2026-09-15: 1.66°C    year24 1.5°C  delta -0.130,  summed=24.62  67.4603 mK
2026-09-16: 1.67°C    year24 1.5°C  delta -0.175,  summed=24.45  66.9808 mK
2026-09-17: 1.64°C    year24 1.5°C  delta -0.138,  summed=24.31  66.6027 mK
2026-09-18: 1.61°C    year24 1.6°C  delta -0.052,  summed=24.26  66.4603 mK
2026-09-19: 1.61°C    year24 1.6°C  delta -0.047,  summed=24.21  66.3315 mK
2026-09-20: 1.64°C    year24 1.5°C  delta -0.119,  summed=24.09  66.0055 mK
2026-09-21: 1.68°C    year24 1.5°C  delta -0.191,  summed=23.90  65.4822 mK
2026-09-22: 1.66°C    year24 1.5°C  delta -0.122,  summed=23.78  65.1479 mK
2026-09-23: 1.69°C    year24 1.5°C  delta -0.145,  summed=23.63  64.7507 mK
2026-09-24: 1.74°C    year24 1.6°C  delta -0.118,  summed=23.52  64.4274 mK
2026-09-25: 1.76°C    year24 1.7°C  delta -0.078,  summed=23.44  64.2137 mK
2026-09-26: 1.77°C    year24 1.7°C  delta -0.061,  summed=23.38  64.0466 mK
2026-09-27: 1.76°C    year24 1.7°C  delta -0.055,  summed=23.32  63.8959 mK
2026-09-28: 1.73°C    year24 1.7°C  delta -0.051,  summed=23.27  63.7562 mK
2026-09-29: 1.66°C    year24 1.7°C  delta -0.003,  summed=23.27  63.7479 mK
2026-09-30: 1.60°C    year24 1.6°C  delta 0.027,  summed=23.30  63.8219 mK
2026-10-01: 1.57°C    year24 1.6°C  delta 0.020,  summed=23.32  63.8767 mK
2026-10-02: 1.56°C    year24 1.6°C  delta 0.012,  summed=23.33  63.9096 mK
2026-10-03: 1.57°C    year24 1.5°C  delta -0.048,  summed=23.28  63.7781 mK
2026-10-04: 1.59°C    year24 1.5°C  delta -0.040,  summed=23.24  63.6685 mK
2026-10-05: 1.66°C    year24 1.7°C  delta -0.010,  summed=23.23  63.6411 mK
2026-10-06: 1.73°C    year24 1.7°C  delta -0.054,  summed=23.18  63.4932 mK
2026-10-07: 1.77°C    year24 1.7°C  delta -0.081,  summed=23.09  63.2712 mK
2026-10-08: 1.80°C    year24 1.7°C  delta -0.102,  summed=22.99  62.9918 mK
2026-10-09: 1.79°C    year24 1.7°C  delta -0.115,  summed=22.88  62.6767 mK
2026-10-10: 1.78°C    year24 1.6°C  delta -0.139,  summed=22.74  62.2959 mK
2026-10-11: 1.77°C    year24 1.6°C  delta -0.170,  summed=22.57  61.8301 mK
2026-10-12: 1.75°C    year24 1.6°C  delta -0.141,  summed=22.43  61.4438 mK
2026-10-13: 1.75°C    year24 1.7°C  delta -0.094,  summed=22.33  61.1863 mK
2026-10-14: 1.75°C    year24 1.6°C  delta -0.121,  summed=22.21  60.8548 mK
2026-10-15: 1.77°C    year24 1.6°C  delta -0.162,  summed=22.05  60.4110 mK
2026-10-16: 1.79°C    year24 1.6°C  delta -0.183,  summed=21.87  59.9096 mK
2026-10-17: 1.78°C    year24 1.6°C  delta -0.171,  summed=21.70  59.4411 mK
2026-10-18: 1.77°C    year24 1.6°C  delta -0.219,  summed=21.48  58.8411 mK
2026-10-19: 1.77°C    year24 1.6°C  delta -0.223,  summed=21.25  58.2301 mK
2026-10-20: 1.81°C    year24 1.6°C  delta -0.163,  summed=21.09  57.7836 mK
2026-10-21: 1.92°C    year24 1.7°C  delta -0.226,  summed=20.87  57.1644 mK
2026-10-22: 1.97°C    year24 1.7°C  delta -0.249,  summed=20.62  56.4822 mK
2026-10-23: 1.96°C    year24 1.8°C  delta -0.191,  summed=20.43  55.9589 mK
2026-10-24: 1.90°C    year24 1.8°C  delta -0.096,  summed=20.33  55.6959 mK
2026-10-25: 1.83°C    year24 1.8°C  delta -0.047,  summed=20.28  55.5671 mK
2026-10-26: 1.75°C    year24 1.7°C  delta -0.012,  summed=20.27  55.5342 mK
2026-10-27: 1.78°C    year24 1.8°C  delta 0.014,  summed=20.28  55.5726 mK
2026-10-28: 1.82°C    year24 1.9°C  delta 0.032,  summed=20.32  55.6603 mK
2026-10-29: 1.88°C    year24 1.8°C  delta -0.031,  summed=20.29  55.5753 mK
2026-10-30: 1.95°C    year24 1.9°C  delta -0.085,  summed=20.20  55.3425 mK
2026-10-31: 1.98°C    year24 1.8°C  delta -0.153,  summed=20.05  54.9233 mK
2026-11-01: 1.96°C    year24 1.8°C  delta -0.162,  summed=19.89  54.4795 mK
2026-11-02: 1.99°C    year24 1.8°C  delta -0.207,  summed=19.68  53.9123 mK
2026-11-03: 2.04°C    year24 1.8°C  delta -0.282,  summed=19.40  53.1397 mK
2026-11-04: 2.03°C    year24 1.7°C  delta -0.315,  summed=19.08  52.2767 mK
2026-11-05: 1.99°C    year24 1.7°C  delta -0.290,  summed=18.79  51.4822 mK
2026-11-06: 1.92°C    year24 1.7°C  delta -0.207,  summed=18.58  50.9151 mK
2026-11-07: 1.86°C    year24 1.7°C  delta -0.185,  summed=18.40  50.4082 mK
2026-11-08: 1.86°C    year24 1.7°C  delta -0.183,  summed=18.22  49.9068 mK
2026-11-09: 1.85°C    year24 1.7°C  delta -0.131,  summed=18.09  49.5479 mK
2026-11-10: 1.88°C    year24 1.7°C  delta -0.169,  summed=17.92  49.0849 mK
2026-11-11: 1.91°C    year24 1.6°C  delta -0.287,  summed=17.63  48.2986 mK
2026-11-12: 1.98°C    year24 1.6°C  delta -0.421,  summed=17.21  47.1452 mK
2026-11-13: 2.00°C    year24 1.5°C  delta -0.492,  summed=16.72  45.7973 mK
2026-11-14: 1.98°C    year24 1.5°C  delta -0.499,  summed=16.22  44.4301 mK
2026-11-15: 1.95°C    year24 1.5°C  delta -0.451,  summed=15.77  43.1945 mK
2026-11-16: 1.96°C    year24 1.6°C  delta -0.410,  summed=15.36  42.0712 mK
2026-11-17: 1.95°C    year24 1.5°C  delta -0.430,  summed=14.93  40.8932 mK
2026-11-18: 1.98°C    year24 1.5°C  delta -0.439,  summed=14.49  39.6904 mK
2026-11-19: 2.04°C    year24 1.6°C  delta -0.488,  summed=14.00  38.3534 mK
2026-11-20: 2.11°C    year24 1.6°C  delta -0.529,  summed=13.47  36.9041 mK
2026-11-21: 2.15°C    year24 1.6°C  delta -0.542,  summed=12.93  35.4192 mK
2026-11-22: 2.21°C    year24 1.6°C  delta -0.570,  summed=12.36  33.8575 mK
2026-11-23: 2.22°C    year24 1.6°C  delta -0.597,  summed=11.76  32.2219 mK
2026-11-24: 2.17°C    year24 1.6°C  delta -0.576,  summed=11.19  30.6438 mK
2026-11-25: 2.14°C    year24 1.6°C  delta -0.577,  summed=10.61  29.0630 mK
2026-11-26: 2.17°C    year24 1.6°C  delta -0.589,  summed=10.02  27.4493 mK
2026-11-27: 2.26°C    year24 1.6°C  delta -0.658,  summed=9.36  25.6466 mK
2026-11-28: 2.27°C    year24 1.5°C  delta -0.748,  summed=8.61  23.5973 mK
2026-11-29: 2.21°C    year24 1.4°C  delta -0.766,  summed=7.85  21.4986 mK
2026-11-30: 2.16°C    year24 1.5°C  delta -0.695,  summed=7.15  19.5945 mK
2026-12-01: 2.12°C    year24 1.5°C  delta -0.600,  summed=6.55  17.9507 mK
2026-12-02: 2.03°C    year24 1.5°C  delta -0.514,  summed=6.04  16.5425 mK
2026-12-03: 1.97°C    year24 1.6°C  delta -0.414,  summed=5.62  15.4082 mK
2026-12-04: 1.94°C    year24 1.6°C  delta -0.317,  summed=5.31  14.5397 mK
2026-12-05: 1.93°C    year24 1.7°C  delta -0.243,  summed=5.06  13.8740 mK
2026-12-06: 1.89°C    year24 1.7°C  delta -0.167,  summed=4.90  13.4164 mK
2026-12-07: 1.80°C    year24 1.7°C  delta -0.087,  summed=4.81  13.1781 mK
2026-12-08: 1.77°C    year24 1.7°C  delta -0.115,  summed=4.70  12.8630 mK
2026-12-09: 1.80°C    year24 1.6°C  delta -0.164,  summed=4.53  12.4137 mK
2026-12-10: 1.81°C    year24 1.7°C  delta -0.162,  summed=4.37  11.9699 mK
2026-12-11: 1.79°C    year24 1.6°C  delta -0.151,  summed=4.22  11.5562 mK
2026-12-12: 1.77°C    year24 1.6°C  delta -0.152,  summed=4.07  11.1397 mK
   sum out of 345 days 4.0660 every day 0.2033  
thomasboettcher@MacBookAir 5_CO2_EEI_T % 

######################################
    # frame6.20 calculate rolling 365 average line 1190
    data["temperature_average_365_days"] = (
        data["ano_91-20"].rolling(window=365, min_periods=365).mean()
        + frame5_offset
    )


###########################################################################
# frame7: daily_temperature_offset instead of adding constant 0.88°C 
###########################################################################
def daily_temperature_offset(n):
    day_number = np.asarray(n, dtype=float)
    return (
        0.88
        + 0.05 * np.sin(2 * np.pi * (day_number - 0.5) / 365.0)
        + 0.07 * np.cos(2 * np.pi * (day_number - 0.5) / 365.0)
    )

    

modify
data_processing_create68_running_average()
and use
daily_temperature_offset(n)
instead of frame5_offset



"""