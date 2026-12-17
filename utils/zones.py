#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import matplotlib.patches as mpatches
import cartopy.crs as ccrs

# =============================================================================
# Zones
# =============================================================================

def get_domain_HMA():
    latlim = slice(20,45)
    lonlim = slice(60,110)
    
    return latlim, lonlim

def get_domain_NAE():
    latlim = slice(20,70)
    lonlim = slice(-90,40)

    return latlim, lonlim

# HKK: Hindu-Kush / Karakoram / Western Himalay
# HM: Central and Est Himalaya
# TB: Tibetan Plateau
def get_zones():
    #lonlim_HK = slice(70, 81 ); latlim_HK = slice(31, 40)
    #lonlim_HM = slice(79, 98 ); latlim_HM = slice(26, 31)
    #lonlim_TP = slice(81, 104); latlim_TP = slice(31, 39)
    lonlim_HK = slice(70, 82 ); latlim_HK = slice(29, 40)
    lonlim_HM = slice(79, 98 ); latlim_HM = slice(26, 29)
    lonlim_TP = slice(82, 98); latlim_TP = slice(29, 34)
    
    return lonlim_HK, latlim_HK, lonlim_HM, latlim_HM, lonlim_TP, latlim_TP

def get_zones_AL():
    lonlim_NAE = slice(270, 40); latlim_NAE = slice(20, 70)
    lonlim_AL = slice(5, 13 ); latlim_AL = slice(43.5, 48)

    return lonlim_NAE, latlim_NAE, lonlim_AL, latlim_AL

def plot_zones(ax):
    lonlim_HK, latlim_HK, lonlim_HM, latlim_HM, lonlim_TP, latlim_TP = get_zones()
    
    # HKK
    ax.text(lonlim_HK.start+0.5, latlim_HK.stop-2, 'HKK', zorder=10)
    ax.add_patch(
        mpatches.Rectangle(
            xy = [lonlim_HK.start, latlim_HK.start], 
            width = lonlim_HK.stop-lonlim_HK.start, height = latlim_HK.stop-latlim_HK.start,
            transform = ccrs.PlateCarree(), fill = False, zorder=10
        )
    )

    # HM
    ax.text(lonlim_HM.start+0.5, latlim_HM.stop-2, 'HM', zorder=10)
    ax.add_patch(
        mpatches.Rectangle(
            xy = [lonlim_HM.start, latlim_HM.start], 
            width = lonlim_HM.stop-lonlim_HM.start, height = latlim_HM.stop-latlim_HM.start,
            transform = ccrs.PlateCarree(), fill = False, zorder=10
        )
    )

    # TP
    ax.text(lonlim_TP.start+0.5, latlim_TP.stop-2, 'TP', zorder=10)
    ax.add_patch(
        mpatches.Rectangle(
            xy = [lonlim_TP.start, latlim_TP.start], 
            width = lonlim_TP.stop-lonlim_TP.start, height = latlim_TP.stop-latlim_TP.start,
            transform = ccrs.PlateCarree(), fill = False, zorder=10
        )
    )
    
    return None

def plot_zones_AL(ax):
    lonlim_AL, latlim_AL = get_zones_AL()

    #?| AL
    ax.text(lonlim_AL.start+0.5, latlim_AL.stop-2, 'ALPES', zorder=10)
    ax.add_patch(
        mpatches.Rectangle(
            xy = [lonlim_AL.start, latlim_AL.start],
            width = lonlim_AL.stop-lonlim_AL.start, height = latlim_AL.stop-latlim_AL.start,
            transform = ccrs.PlateCarree(), fill = False, zorder=10
        )
    )
    return None
