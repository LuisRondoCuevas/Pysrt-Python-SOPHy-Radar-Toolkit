#!/usr/bin/env python
# coding: utf-8

"""
Created on Tue Sep 20 10:54:52 2022

@author: Jose Rondo Cuevas
"""

import pyart
import glob  # For populating the list of files
import netCDF4
import numpy as np

def make_ppi_radar(ngates, rays_per_sweep, nsweeps):
    
    radar = pyart.testing.make_empty_ppi_radar(ngates, rays_per_sweep, nsweeps)
    
    return radar

def make_rhi_radar(ngates, rays_per_sweep, nsweeps):
    
    radar = pyart.testing.make_empty_rhi_radar(ngates, rays_per_sweep, nsweeps)
    
    return radar




