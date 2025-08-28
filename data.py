#!/usr/bin/env python
# coding: utf-8

"""
Created on Mon Sep 20 11:57:52 2022

@author: Jose Rondo Cuevas
"""

from PX1000.polarimetric_variables import *
from SOPHy.polarimetric_variables import *
from data_correction import *
import glob  # For populating the list of files

class block_data:
    
    def __init__(self, radarModel, path, periodo):
        
        self.radarModel=radarModel
        self.periodo=periodo
        self.path=path
        
    def data(self, variable):
        if self.radarModel=='PX1000':
            path = glob.glob(self.path)
            
            if variable=='reflectivity':
                data=p_reflectivity(path, self.periodo)
            elif variable=='differential reflectivity':
                data=p_differential_reflectivity(path, self.periodo)
            elif variable=='cross correlation coefficient':
                data=p_cross_correlation_coefficient(path, self.periodo)
        
        if self.radarModel=='SOPHy':
            path = glob.glob(self.path)
            
            if variable=='reflectivity':
                data=reflectivity(path, self.periodo)
            elif variable=='differential reflectivity':
                data=differential_reflectivity(path, self.periodo)
            elif variable=='cross correlation coefficient':
                data=cross_correlation_coefficient(path, self.periodo)
            elif variable=='differential phase':
                data=differential_phase(path, self.periodo)
            
        return data
        
    def extreme_values(self, data, value):

        dat=extreme_values(data,value)
        
        return dat
    
    def umbral(self, data, value, flag):

        dat=umbral(data,value,flag)
        
        return dat
    
    def ring_correction(self, data, value):
        
        dat=ring_correction(data,value)
        
        return dat
    
    def clutter_correction(self, data_z, data_zdr, data_rho, data_phi):
        
        data_z,data_zdr,data_rho,data_phi=clutter_correction(data_z, data_zdr, data_rho, data_phi)
        
        return data_z,data_zdr,data_rho,data_phi
    
    def vflip(self, data, flag):
        
        dat=vflip(data, flag)
        
        return dat
    
    def kdp_from_phidp(self, data_z, data_rho, data_phi):
        
        dat=kdp_from_phidp(data_z, data_rho, data_phi)
        
        return dat
    
    def metadata(self):
        
        if self.radarModel=='PX1000':
        
            path = glob.glob(self.path)
            cut_path=path[18*self.periodo[0]:18*self.periodo[1]]
            azi=np.empty((len(cut_path),)+(360,))
            ele=np.empty((len(cut_path),)+(360,))
            time=[] #list
            
            for i in range(len(cut_path)):
                data=netCDF4.Dataset(cut_path[i])
                azi[i]=np.array(data['Azimuth'])
                ele[i]=np.array(data['Elevation'])
                time.append(cut_path[i][44:50])
            
            metadata={'azimuth':azi,
                  'elevation':ele,
                  'time':time}
            
        if self.radarModel=='SOPHy':
            
            path = glob.glob(self.path)
            cut_path=path[self.periodo[0]:self.periodo[1]]
            azi=[]
            ele=[]
            time=[]
            date=[]
            
            for i in range(len(cut_path)):
                hf=h5py.File(path[i], 'r')
                met=hf.get('Metadata')
                azi.append(np.array(met['azimuth']))
                ele.append(np.array(met['elevation']))
                
                hrs=int(path[i].split('_')[-3][:2])-5
                mins=path[i].split('_')[-3][2:4]
                segs=path[i].split('_')[-3][4:6]
                
                year=path[i].split('_')[-4][:4]
                mon=path[i].split('_')[-4][4:6]
                day=path[i].split('_')[-4][6:8]
                
                if hrs<0:
                    hrs=-1
                time.append(str(hrs)+':'+mins+':'+segs)
                date.append(day+'/'+mon+'/'+year)
                
                metadata={'azimuth':azi,
                      'elevation':ele,
                      'time':time,
                      'date':date}
            
        return metadata
    #def merge_data(self):
    #    dat=np.empty((len(data),) + (7 ,len(data[:,0]), len(data[0,:])))
    #    dat[:,0]=data
    #    dat[:,1]=data1
        




