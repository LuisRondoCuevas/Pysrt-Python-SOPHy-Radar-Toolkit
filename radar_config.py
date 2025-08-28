#!/usr/bin/env python
# coding: utf-8

"""
Created on Tue Sep 20 16:38:52 2022

@author: Jose Rondo Cuevas
"""

import numpy as np
import pyart 

class adjusted_radar:
    def __init__(self, name, radar, location, azimuth, elevation, ngates, rotation):
        self.name=name
        self.radar=radar
        self.location=location
        self.azimuth=azimuth
        self.elevation=elevation
        self.ngates=ngates
        self.rotation=rotation
    
    def setup(self):
        metadata = {'instrument_name': self.name}
        #time={'data': time_array, 'units': 'seconds since 2018-02-15 03:30:21', 'calendar': 'standard'}
        rotation=self.rotation
        lat=np.array(self.location[0])
        lon=np.array(self.location[1])
        lat_axis = {
                'data':  lat,
                'long_name': 'Latitude for points in Cartesian system',
                'axis': 'YX',
                'units': 'degree_N',
                'standard_name': 'latitude',
                    }

        lon_axis = {
                'data': lon,
                'long_name': 'Longitude for points in Cartesian system',
                'axis': 'YX',
                'units': 'degree_E',
                'standard_name': 'longitude',
                    }
        rang= np.linspace(0.0, 60.0*(self.ngates-1), self.ngates)
        new_range={'data':  rang,
                'long_name': 'rango 60 km',
                'units': 'metros',
                'standard_name': 'rango'}
        
        self.radar.metadata=metadata
        #radar.time=time
        self.radar.rotation=rotation
        self.radar.latitude=lat_axis
        self.radar.longitude=lon_axis
        self.radar.range=new_range
        
        return self.radar

    def add_field(self, field, ref_dict, data, replace_existing=False):
        
        ref_dict['data']=data
        
        self.radar.add_field(field, ref_dict, replace_existing=replace_existing)
        self.radar.fields.keys()
        
    def save_radar(self, path):
        
        pyart.io.write_cfradial(path, self.radar)
        






