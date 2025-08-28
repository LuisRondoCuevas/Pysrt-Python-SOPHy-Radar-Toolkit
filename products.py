#!/usr/bin/env python
# coding: utf-8

"""
Created on Mon Sep 26 10:56:22 2022

@author: Jose Rondo Cuevas
"""

from qpe_algorithms import *

class qpe_estimation:
    def __init__(self, radar):
        self.radar=radar
        
    def rain_rate_z(self, alpha, beta, z_field, rr_field):
        
        rr=est_rain_rate_z(self.radar, alpha, beta, z_field, rr_field)
        
        return 
    
    def rain_rate_z_per_hour(self, method, data):
    
        rr_acu=est_rain_rate_z_per_hour(method, data)
        
        return rr_acu
    
    def data_for_qpe(self, data_z,data_zdr,data_rho,data_kdp,aci,rng,path,limits):
        
        z_data, zdr_data, rho_data, kdp_data=data_for_qpe(data_z,data_zdr,data_rho,data_kdp,aci,rng,path,limits)
        
        return z_data, zdr_data, rho_data, kdp_data
    
class hydro_classification:
    def __init__(self, radar):
        self.radar=radar
        




