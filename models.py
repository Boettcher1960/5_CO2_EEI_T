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
#  ( 41.22 open https://ceres-tool.larc.nasa.gov/ord-tool/srbavg )
#  41.1 open  https://ceres-tool.larc.nasa.gov/ord-tool/
#  41.2    select first product EBAF - TOA (Ed4.2.1) access data
#  41.3    mark TOA Fluxes
#  41.4    mark Solar Flux 
#  41.5    mark monthly 
#  41.6    mark Global mean
#  41.7    on bottom mouse click on Visualize Data
#  41.8    new window appears     https://ceres-tool.larc.nasa.gov/ord-tool/srbavg
#  41.9       select file 3 
# 41.10 download   CERES_EBAF-TOA_Ed4.2.1_TOA_Net_Flux_-_All-Sky_March-2000toOctober-2026.txt
# 41.11 copy txt to ceres/CERES_EBAF-TOA_Ed4.2.1_TOA_Net_Flux_-_All-Sky_March-2000toOctober-2026.txt
# 41.12 in config.py set the path 
#       p61raw = "ceres/CERES_EBAF-TOA_Ed4.2.1_TOA_Net_Flux_-_All-Sky_March-2000toOctober-2026.txt" # raw CERES downloaded 
#
# 41.13   select file 1  in window   https://ceres-tool.larc.nasa.gov/ord-tool/srbavg
# 41.14 download CERES_EBAF-TOA_Ed4.2.1_TOA_Shortwave_Flux_-_All-Sky_March-2000toOctober-2026.txt
# 41.15 copy txt to ceres/CERES_EBAF-TOA_Ed4.2.1_TOA_Shortwave_Flux_-_All-Sky_March-2000toOctober-2026.txt
# 41.16 edit data_processing.py line 334
#       with open('ceres/CERES_EBAF-TOA_Ed4.2.1_TOA_Shortwave_Flux_-_All-Sky_March-2000toOctober-2026.txt', 'r') as f:
#      
# 41.17 select file 2 in window   https://ceres-tool.larc.nasa.gov/ord-tool/srbavg
# 41.18 download   CERES_EBAF-TOA_Ed4.2.1_TOA_Longwave_Flux_-_All-Sky_March-2000toOctober-2026.txt
# 41.19 copy to   ceres/CERES_EBAF-TOA_Ed4.2.1_TOA_Longwave_Flux_-_All-Sky_March-2000toOctober-2026.txt
# 41.20 edit data_processing.py line 364
#       with open('ceres/CERES_EBAF-TOA_Ed4.2.1_TOA_Shortwave_Flux_-_All-Sky_March-2000toOctober-2026.txt', 'r') as f:
# 41.21 select file 4 in window   https://ceres-tool.larc.nasa.gov/ord-tool/srbavg
# 41.22 download CERES_EBAF-TOA_Ed4.2.1_Incoming_Solar_Flux_March-2000toOctober-2026.txt
# 41.23 copy txt to  work/CERES_EBAF-TOA_Ed4.2.1_Incoming_Solar_Flux_March-2000toOctober-2026.txt
#                   ceres/CERES_EBAF-TOA_Ed4.2.1_Incoming_Solar_Flux_March-2000toOctober-2026.txt
# 41.24 edit data_processing.py line 413
#       with open('ceres/CERES_EBAF-TOA_Ed4.2.1_Incoming_Solar_Flux_March-2000toOctober-2026.txt', 'r') as f:
# 42 ---  plot42_EEI_48month ---
# 41.25 run with play_61_EEI = 48   
# 41.26 copy ceres/-61c_out_EEI.csv to  ceres/42_EEI48month_2026.csv
# 41.27 old in main.py  line 298      data['ceres_42'] = pd.read_csv("read_csv/_42_EEI48month_2026_07.csv")
# 41.27 new in main.py  line 298      data['ceres_42'] = pd.read_csv("ceres/42_EEI48month_2026.csv")
# 43 ---  plot43_eei_12month ---
# 41.28 run with play_61_EEI = 12   
# 41.29 copy ceres/-61c_out_EEI.csv to  ceres/43_EEI12month_2026.csv
# 41.30 in main.py line 238   data['ceres_43'] = pd.read_csv("ceres/43_EEI12month_2026.csv")
# 44 --- part44_ceres_eei ---
# 41.32 main 245 data['ceres_custom'] = pd.read_csv("ceres/43_EEI12month_2026.csv")
#       nicht gut, part44_ceres_eei ist wie plot43_eei_12month
# frame4 --------------------
# 41.40 run with frame4 = 48 
#        EEI = 0.000844284(year - 2005)^2 +0.029596477(year - 2005) +0.473924168 W/m²; 
#        Figure 4  linear fit: EEI = 0.047885872(year - 2005) +0.408158029 W/m²; R² = 0.950318
#        rename  ceres/61b_out_in_ceres.csv
# 41.42  the file            ceres/file404_48Month.csv is created by ceres_eei_frame4()
#        404.34  copy the file read_csv/_28_EEI_calc_Sep2026_48Month.csv
#        404.35  edit cees line 40 df28g = pd.read_csv("read_csv/_28_EEI_calc_Sep2026_48Month.csv") # made by frame4
#
# 66 --- play_66_OLR = 48 ---
# 41.47 in config.py set play_66_OLR = 48 
# 41.48 in config.py set line3_play = 66 
# 41.49 replace   ceres/CERES_EBAF-TOA_Ed4.2.1_TOA_Longwave_Flux_-_All-Sky_March-2000toOctober-2026.txt
# 41.50 replace line 339 ceres/-66b_OLR_raw.csv
# 41.51 replace line 354 ceres/-66c_OLR.csv    column OLR48
# 45 --- plot45_OLR         = 4
# 41.53 copy ceres/-66c_OLR.csv to ceres/45_OLR_48month_2026.csv
# 41.54 main 247    data['ceres_45'] = pd.read_csv("ceres/45_OLR_48month_2026.csv")
#      
# 67 --- play_67_albedo = 48 ---
# 41.56 config.py set play_67_albedo = 48
# 41.57 ceres.py line 379  replace  ceres/CERES_raw.csv    
# 41.58 ceres.py line 379  replace  ceres/-67b_sw_out.csv 
# 41.59 ceres.py line 379  replace  ceres/-67c-CERES_ASR3.csv  
# 41.60 ceres.py line 404  replace  ceres/-67d-CERES_ASR2.csv  
# 41.61 ceres.py line 404  replace  ceres/67_CERES_albedo.csvv
# 46 --- plot46_ASR = 2 ---
# 41.62 duplizieren -67d-CERES_ASR2.csv  copy to
# 41.63             ceres/46_ASR_48month_2026.csv
# 41.64 in main.py  line 251 rename      data['ceres_46'] = pd.read_csv("ceres/46_ASR_48month_2026.csv")                                               
# 47 --- plot47_albedo48 ----
# 41.65 run with play_67_albedo = 48
# 41.66 copy /ceres/67_CERES_albedo.csv to  /ceres/47_albedo_48_month.csv
# 41.67      dokumente/5_CO2_EEI_T/ceres/47_albedo_48_month.csv
# 41.68 new in main.py  line 255      data['ceres_47'] = pd.read_csv("ceres/47_albedo_48_month.csv")
#
# 41.69.end all ceres tasks done   




#################################################################
# plot42_EEI_48month ############################################
############### see 41 process 4 CERES files ####################
# 42 ---  plot42_EEI_48month ---
# 42.1 open https://ceres-tool.larc.nasa.gov/ord-tool/srbavg
# 41.10 download   CERES_EBAF-TOA_Ed4.2.1_TOA_Net_Flux_-_All-Sky_March-2000toOctober-2026.txt
# 41.11 copy txt to ceres/CERES_EBAF-TOA_Ed4.2.1_TOA_Net_Flux_-_All-Sky_March-2000toOctober-2026.txt
# 41.12 in config.py set the path 
#       p61raw = "ceres/CERES_EBAF-TOA_Ed4.2.1_TOA_Net_Flux_-_All-Sky_March-2000toOctober-2026.txt" # raw CERES downloaded 
# 41.25 run with play_61_EEI = 48   
# 41.26 copy ceres/-61c_out_EEI.csv to  ceres/42_EEI48month_2026.csv
# 41.27 old in main.py  line 298      data['ceres_42'] = pd.read_csv("read_csv/_42_EEI48month_2026_07.csv")
# 41.27 new in main.py  line 298      data['ceres_42'] = pd.read_csv("ceres/42_EEI48month_2026.csv")
#
# 2026.10.15 plots  plot42_EEI_48month = 2,3,4
# 2026.11.23 plots  plot42_EEI_48month = 3
# 2026.12.28 plots  plot42_EEI_48month = 3


#################################################################
# plot43_eei_12month ############################################
############### see 41 process 4 CERES files ####################
# 43.1 open https://ceres-tool.larc.nasa.gov/ord-tool/srbavg
# 41.10 download   CERES_EBAF-TOA_Ed4.2.1_TOA_Net_Flux_-_All-Sky_March-2000toOctober-2026.txt
# 41.28 run with play_61_EEI = 12   
# 41.29 copy ceres/-61c_out_EEI.csv to  ceres/43_EEI12month_2026.csv
# 41.30 in main.py line 238   data['ceres_43'] = pd.read_csv("ceres/43_EEI12month_2026.csv")
#
# 2026.11.23 plots plot43_eei_12month = 2, 3, 4 


#################################################################
# part44_ceres_eei ############################################
############### old EEI processing ####################
# 44.1 open https://ceres-tool.larc.nasa.gov/ord-tool/srbavg
# 41.10 download   CERES_EBAF-TOA_Ed4.2.1_TOA_Net_Flux_-_All-Sky_March-2000toOctober-2026.txt
# 41.32 main 245 data['ceres_custom'] = pd.read_csv("ceres/43_EEI12month_2026.csv")
#       nicht gut, part44_ceres_eei ist wie plot43_eei_12month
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
# 41.11 copy to   ceres/CERES_EBAF-TOA_Ed4.2.1_TOA_Longwave_Flux_-_All-Sky_March-2000toOctober-2026.txt
# 45.12 in config.py set play_66_OLR = 48 
# 41.13 the new file  ceres/-66c_OLR.csv has the column OLR48 
#        copy to ceres/45_OLR_48month_2026.csv
# 41.22 to   read_csv/_45_OLR_48month_2026_08.csv    data['ceres_45'] = pd.read_csv("ceres/45_OLR_48month_2026.csv")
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
#       dokumente/5_CO2_EEI_T/ceres/CERES_raw.csv is produced with column ASR
# 46.28 copy dokumente/5_CO2_EEI_T/ceres/-67d-CERES_ASR2.csv to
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
# 41.59 copy dokumente/5_CO2_EEI_T/ceres/67_CERES_albedo.csv to
# 41.60      dokumente/5_CO2_EEI_T/ceres/47_albedo_48_month.csv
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
#  old_62.32.2 copy dokumente/5_CO2_EEI_T/ceres/-66c_OLR.csv to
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
# 41.11 copy to   ceres/CERES_EBAF-TOA_Ed4.2.1_TOA_Longwave_Flux_-_All-Sky_March-2000toOctober-2026.txt
# 41.39  ceres line 333 edit    df66b = convert66_txt_to_csv('ceres/CERES_EBAF-TOA_Ed4.2.1_TOA_Longwave_Flux_-_All-Sky_March-2000toOctober-2026.txt', 
#        df66c = create404_running_average( 'ceres/-66b_OLR_raw.csv', 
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
# 67.31 with   play_67_albedo = 48  ceres/67_CERES_albedo.csv is created with averaged albedo48 column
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
#  https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels
#        https://earthkit.ecmwf.int/
#
# https://medium.com/@schrapff.ant/global-warming-levels-explained-with-data-code-0322f9f8fdb3
#
# • copernicus_monthly_offset_C: Der offizielle monatliche Offset von Copernicus (von 0,80 °C im Juli/August bis 0,96 °C im Januar/Februar).
# • daily_interpolated_offset_C: Ein über die Monatsmitten hinweg geglätteter Tages-Offset 
#       ohne harte Stufensprünge an den Monatswechseln 
#       (inklusive Mittelwertbildung am 29. Februar gemäß Copernicus-Methodik).
# • copernicus_annual_offset_C: Der konstante Jahres-Offset (0,88 °C) als Vergleichswert.
#
###########################################################################
# data_processing daily_temperature_offset instead of adding constant 0.88°C 
###########################################################################
# def daily_temperature_offset(n):
#    day_number = np.asarray(n, dtype=float)
#    return (
#        0.88
#        + 0.05 * np.sin(2 * np.pi * (day_number - 0.5) / 365.0)
#        + 0.07 * np.cos(2 * np.pi * (day_number - 0.5) / 365.0)    )
#
# https://github.com/tsjuri/earthindicators/blob/main/data/era5_t2_global_daily.csv
# https://sites.ecmwf.int/data/climatepulse/data/series/era5_daily_series_2t_global.csv
#
#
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
df65a = create67_running_average( 'ceres/CERES_raw.csv', 
                                         'work/_CERES_65_ASR.csv',


dp 243              def create67_running_average(input_csv,  # 'work/_66b_OLR_raw.csv'  _CERES_raw.csv
                             output_csv, # 'ceres/-66c_OLR.csv',     _CERES_65_ASR.csv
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
  393:        df67c = create67_running_average( 'ceres/CERES_raw.csv', 
  394                                           'ceres/-67d-CERES_ASR2.csv',                            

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
        f"Frame5: ERA5 temperature average and linear and quadratic trends {rolling_rows}",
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

modify
temp_era5_frame7
and print the last 10 values 
2026 temperature, 2024 temperature, cumulative difference , date
after
print("                             frame7.300   ")
2026-12-03   2026-12-13


modify
temp_era5_frame7
and plot the last  value
2026 temperature,  cumulative difference , date
inside the frame7 on the right side 20 points above the x axis
frame5 = 0  #  365, 720, 1095, 1461,

make a new file
hansen.py
with the new function
hansen_era5_frame8():
use all
temp_era5_frame5() functionality.
additionally add brown rectangles for
SON September October November seasonal mean
data like in
https://www.columbia.edu/~jeh1/Data/Temperature/#fig1g
plot the seasonal mean SON
print the seasonal mean SON
plot frame8 = 365 in blue color like
https://www.columbia.edu/~jeh1/Data/Temperature/#fig1g



Seasonal means are plotted for DJF, MAM, JJA, and SON

https://substack.com/home/post/p-228881062



splitt the two functions to enable individual annotations.
leave 
def temp_era5_frame5() in temp.py with no parameter
in hansen.py
copy all items into
hansen_era5_frame8(): with no parameter


in the file
hansen.py
with the new function
hansen_era5_frame8():

in the file
hansen_era5_frame8()
connect SON with DJF
like in
https://www.columbia.edu/~jeh1/Data/Temperature/#fig1g

after
print(f"hansen_962: end of frame8_era5_temperature.png")
print the seasonal mean SON_1997
print the seasonal mean DJF_1998
print the seasonal mean SON_2015
print the seasonal mean DJF_2016
print the seasonal mean SON_2026
before
print(f"hansen_963: end of frame8_era5_temperature.png")


in the function
hansen_era5_frame8()
connect SON with DJF
like in
https://www.columbia.edu/~jeh1/Data/Temperature/#fig1g


in the function
hansen_era5_frame8()
make MAM light green 
add thin lines for every year 
make the lines for every 5 years thicker

MAM march april may seasonal data
like in
https://www.columbia.edu/~jeh1/Data/Temperature/#fig1g

in the function
hansen_era5_frame8()
add 
JJA june july august seasonal data
like in
https://www.columbia.edu/~jeh1/Data/Temperature/#fig1g


in the function
hansen_era5_frame8()
print also
DJF seasonal mean temperature anomaly:

modify
hansen_era5_frame8()
with new parameter
frame8_seasons = 1 # 0 , 1 , 4 , 2

For frame8_seasons == 1 do not plot SON DJF MAM, JJA items.
For frame8_seasons == 1 plot a black square which is the Janury to December average.

For frame8_seasons == 4 plot SON DJF MAM, JJA items.
For frame8_seasons == 4 do not plot a black square which is the Janury to December average.

For frame8_seasons == 2 plot SON DJF items.
For frame8_seasons == 2 do not plot a black square which is the Janury to December average.
For frame8_seasons == 2 do not plot MAM, JJA items.



modify
hansen_era5_frame8()to scale the x axis with dates 
example
x_frame8_min = 2015-09-30   # 2005   2000
x_frame8_max = 2016-05-01   # 2028   2065

modify
main_frame1()
if plot8_hansen_seasons == 0 do nothing
if plot8_hansen_seasons == 4 plot the SON and DJF and MOA and JJA items from    hansen_era5_frame8 into main_frame1().
The scaling for main_frame1() is unchanged: 
x_frame1_min = 1990   # 2005   2000
x_frame1_max = 2027   # 2028   2065
y_68min = 0  # for era5 Temperature
y_68max = 2.4 # for era5 Temperature 

After the line 
# text_line450 plot squares for SON DJF MAM JJA before text8
plot the SON square before the text SON
plot the DJF square before the text DJF
plot the MAM square before the text MAM
plot the JJA square before the text JJA

modify
main_frame1()
to connect the SON and DJF and MOA and JJA items with a black line

modify
main_frame1()
if frame8_seasons == 2 plot only  SON and DJF
if frame8_seasons == 1 do not plot SON DJF MAM, JJA items.
if frame8_seasons == 1 plot a black square which is the Janury to December average.

modify
main_frame1()
if frame8_seasons == 1 plot a black square which is the Janury to December average.
connect the black boxes with a black line

modify
main_frame1()
to print only the year on  x axis
do not print 2027.0
do not print 2026.4

modify
temp_era5_frame7()
print headline
same like in 
hansen_era5_frame8()
# frame8.190 print the headline

modify
temp_era5_frame7()
print one line below
same like in 
hansen_era5_frame8()
# frame8.240   print in line 12 below the plot
    fig.text(
        0.08, # x value 0.5 is middle  0.4 center
        0.01,
        f"{latest_era5_date:%Y-%m-%d} "
        # f"  Temperature={latest_era5_temp}°C  10d={temp_last_10_days:.3f}°C   30d={temp_last_30_days:.3f}°C  90d={temp_last_90_days:.3f}°C  from ERA5 + {frame5_offset} ",
        f"  Temperature={latest_era5_temp:.3f}°C  Last 10days={temp_last_10_days:.3f}°C"
        ha="left",   # ha="center",
        fontsize=12,
    )


modify
temp_era5_frame7()    
format in fontsize=12,
ax.set_xlabel("Calendar day")

modify
temp_era5_frame7()    
format in fontsize=12,
ax.set_ylabel("Temperature anomaly (°C)")

modify
temp_era5_frame7()    
move the text more down and more left, satarting at y axis
# frame7.200 plot text right below

modify
temp_era5_frame7()  
and print the remaining days of 2026
and print 
latest['cumulative_difference'] / remaining days of 2026

modify
text1_frame1
to
to print the latest temperature
after
era5 date 2026-12-16

make a pink arrow from
SON_2015: 1.217 °C
to
DJF_2016: 1.540 °C
in
hansen_era5_frame8()
if 
frame8_dots > 5

modify
hansen_era5_frame8() 
frame8.157  make a orange arrow from     # SON_2026: 1.813 °C to 2027-01-15
frame8.157  make a orange arrow from     # SON_2026: 1.813 °C to 2.2 °C

modify
main_frame1()
if
line2_play == 65 
and
line3_play == 66 
than shade between the lines the color   c65_c66 

modify
main_frame1()
if line2_play == 65 and line3_play == 66 
shade between the lines 
the color   c65_c66 if play_65_ASR > play_66_OLR
the color   c66_c65 if play_65_ASR < play_66_OLR


8
68
65
66

modify
main_frame1()
if p61_color  > 0:
shade between play_61_EE and 0
the color   c65_c66 if play_61_EEI > 0
the color   c66_c65 if play_61_EEI < 0


play_61_EEI = 3   # 2; 12, 24, 36, 48 create 1..12..48..99 CERES EEI.csv _c61_out_ceres.csv // copy to 41_ceres_eei
p61_color = 1 # color EEI below 0 in blue


modify
temp_era5_frame5():
if frame5_modus < 2025 leave the figure as it is.
if frame5_modus > 2025 make frame5 like rockström2026.png
https://www.linkedin.com/pulse/stable-unstable-planet-question-reflection-2026-path-ahead-rockstr%25C3%25B6m-jzmqf/


frame5_modus = 2027 # above 2025 like rockström2026.png , below 2025 old style


modify
temp_era5_frame5():
if frame5_modus > 2025 make frame5 like rockström2026.png

Between 1°C and 1.5°C make yellow color and write "Danger Zone" on the left side
Between 1.5°C and 2°C make color more orange and write "Overshoot Window" on the left side
Above 2°C write "Hothouse Earth" in bold on the left side

Above 2°C write "Hothouse" in red bold on the right side
Above 2°C write "3°C in 2100" in black on the right side
Between 1°C and 2°C write "Overshoot" in green bold on the right side
Between 1°C and 2°C write "peak 1.8°C" in black on the right side
Between 1°C and 2°C write "1.6°C in 2100" in black on the right side

modify
temp_era5_frame5():
on x axis write only 1950  1970  2000 2020 2027 2030  2050  2100

in right_band_labels add item 5, the fontsize
 right_band_labels = (
            (2.75, "Hothouse", "red", "bold",18),
            (2.45, "3°C in 2100", "black", "normal",12),
            (1.9, "Overshoot", "green", "bold",16),
            (1.65, "peak 1.8°C", "black", "normal",12),
            (1.3, "1.6°C in 2100", "black", "normal",12),
        )

modify
temp_era5_frame5():
in right_band_labels add item 6, the x-position
right_band_labels = (
            (2.8, "Hothouse", "red", "bold", 18, 2100),
            (2.6, "3°C in 2100", "black", "normal", 12, 2100),
            (2.15, "Overshoot", "green", "bold", 16, 2025),
            (1.9, "Today", "black", "bold", 16, 2025),
            (1.7, "1.6°C in 2026", "black", "normal", 12, 2025),
            (1.48, "peak 1.8°C", "black", "normal", 12, 2025),
            (1.25, "1.6°C in 2100", "black", "normal", 12, 2025),
        )
        
modify
temp_era5_frame5():
make a white circle with diameter 20pt with black border 3pt at the point 2026.95 1.6°C

modify
main_frame1()
make a pink arrow from
2015.8   SON_2015: 1.217 °C
to
2016.2   DJF_2016: 1.540 °C
and write
2015 El Ninio 0.3°C jump 1.22°C to 1.54°C
same as in frame8


modify
main_frame1()
make a red arrow from
2026.8   : 1.8 °C
to
2027.2   2.2 °C
and write
2027 El Ninio  jump 1.8°C to 2.2°C
same as in frame8


modify
temp_era5_frame5():
to start the x axis at x_frame5_min = 1980  
and end the x axis at x_frame5_max = 2050 


frame2 ersetzen durch frame12

T CO2
create a new frame2 file with a new frame2() function.
copy large parts of frame3 into frame2.

if frame2_x = 22 take plot22_CO2_Mauna_Loa values as x axis
if frame2_x = 55 take plot55_population_on values as x axis
if frame2_y = 79  take era365_79 values as y axis
if frame2_y = 74  take plot74_GIS_T values as y axis



"""