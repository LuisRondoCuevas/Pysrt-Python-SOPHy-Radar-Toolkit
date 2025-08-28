#!/usr/bin/env python
# coding: utf-8

"""
Created on Wed Sep 20 12:03:05 2022

@author: Jose Rondo Cuevas
"""

from pyart.config import get_metadata
from matplotlib.colors import LinearSegmentedColormap
import matplotlib.animation as animation
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import numpy as np
import pyart

def ppi_plot(variable, rad, data, meta, dynamic_radar):
    
    if dynamic_radar: 
        dat=data
        ngates=len(dat[0,:]) # aprox 660 
        rays_per_sweep=len(dat[:,0]) #aprox 377 more or less
        nsweeps=1
        
        radar=pyart.testing.make_empty_ppi_radar(ngates, rays_per_sweep, nsweeps)
    
        radar.metadata=rad.metadata
        #radar.time=time
        radar.rotation=rad.rotation
        radar.latitude=rad.latitude
        radar.longitude=rad.longitude
        radar.range=rad.range
        
    else:
        radar=rad
    
    metadata,i=meta
    time=metadata['time'][i]
    date=metadata['date'][i]
    elev=str(metadata['elevation'][0][i])
    field_info=plot_info(variable, time, date, elev)
    
    ref_dict = get_metadata('Corrected_Intensity')
    ref_dict['data']=data
    radar.add_field(field_info['field'], ref_dict, replace_existing=True)
    
    plt.style.use('classic')
    fig = plt.figure(figsize=[15,10])
    plt.xticks([])
    plt.yticks([])
    display = pyart.graph.RadarMapDisplay(radar)
    display.plot_ppi_map(field_info['field'], title=field_info['title'], resolution='10m',
                vmin=field_info['limits'][0], vmax=field_info['limits'][1], cmap=field_info['cmap'], 
                 norm=None, title_flag=True,min_lat=-12.6, max_lat=-11.5, min_lon=-75.95, max_lon=-74.67,lat_lines=[-11.6,-11.7,-11.8,-11.9,-12,-12.1,-12.2,-12.3,-12.4,-12.5],lon_lines=[-74.8,-75,-75.2,-75.4,-75.6,-75.8],
                     colorbar_label=field_info['colorbar_label'], colorbar_flag=True, projection=ccrs.PlateCarree())
    display.plot_cross_hair(size=2,npts=100)
    display.plot_range_rings(range_rings=[10,30,50], col='black', ls='-',lw=1)
    
    plt.plot([-75.29], [-12.04],
         color='black', linewidth=2, marker='o',
         transform=ccrs.Geodetic(),
         )
    plt.text(-75.29, - 12.04, 'SOPHy',
         horizontalalignment='right',
         transform=ccrs.Geodetic())
    
    plt.plot([-75.069], [-11.938],
         color='blue', linewidth=2, marker='o',
         transform=ccrs.Geodetic(),
         )
    plt.text(-75.069, -11.938, 'EMA 1',
         horizontalalignment='right',
         transform=ccrs.Geodetic())
    
    plt.plot([-75.061], [-11.926],
         color='blue', linewidth=2, marker='o',
         transform=ccrs.Geodetic(),
         )
    plt.text(-75.061, -11.926, 'EMA 2',
         horizontalalignment='right',
         transform=ccrs.Geodetic())
    
    plt.plot([-75.05], [-11.910],
         color='blue', linewidth=2, marker='o',
         transform=ccrs.Geodetic(),
         )
    plt.text(-75.05, -11.910, 'Huaytapallana',
         horizontalalignment='left',
         transform=ccrs.Geodetic())
    
    plt.show()
    
def rhi_plot(variable, rad, data, time, dynamic_radar):
    
    if dynamic_radar: 
        dat=data
        ngates=len(dat[0,:]) # aprox 660 
        rays_per_sweep=len(dat[:,0]) #aprox 377 more or less
        nsweeps=1
        
        radar=pyart.testing.make_empty_rhi_radar(ngates, rays_per_sweep, nsweeps)
    
        radar.metadata=rad.metadata
        #radar.time=time
        radar.rotation=rad.rotation
        radar.latitude=rad.latitude
        radar.longitude=rad.longitude
        radar.range=rad.range
        
    else:
        radar=rad
    
    field_info=plot_info(variable, time)
    
    ref_dict = get_metadata('Corrected_Intensity')
    ref_dict['data']=data
    radar.add_field(field_info['field'], ref_dict, replace_existing=True)
    
    plt.style.use('classic')
    fig = plt.figure(figsize=[15,10])
    #plt.xticks([])
    #plt.yticks([])
    
    display = pyart.graph.RadarMapDisplay(radar)
    display.plot_rhi(field_info['field'], title=field_info['title'],vmin=field_info['limits'][0], vmax=field_info['limits'][1], cmap=field_info['cmap'], 
                 norm=None, title_flag=True,colorbar_label=field_info['colorbar_label'], colorbar_orient='horizontal', colorbar_flag=True)
    
    display.plot_cross_hair(size=2,npts=100)
    display.set_limits((-40, 40), (0, 15))
    
def ppi_plot_gif(variable ,rad, data, times, dynamic_radar, path):
    
    nscans=len(data)
    
    fig = plt.figure(figsize=[18.9,13]) #18.9,13
    plt.style.use('classic')
    
    def animate(nframe):
        
        if dynamic_radar: 
            dat=data[nframe]
            ngates=len(dat[0,:]) # aprox 660 
            rays_per_sweep=len(dat[:,0]) #aprox 377 more or less
            nsweeps=1
            
            radar=pyart.testing.make_empty_ppi_radar(ngates, rays_per_sweep, nsweeps)
        
            radar.metadata=rad.metadata
            #radar.time=time
            radar.rotation=rad.rotation
            radar.latitude=rad.latitude
            radar.longitude=rad.longitude
            radar.range=rad.range
            
        else:
            radar=rad
        
        plt.clf()
        plt.xticks([])
        plt.yticks([])
        field_info=plot_info(variable, times[nframe])

        ref_dict = get_metadata('Corrected_Intensity')
        ref_dict['data']=data[nframe][:,:]
        radar.add_field(field_info['field'], ref_dict, replace_existing=True)

        display = pyart.graph.RadarMapDisplay(radar)
        display.plot_ppi_map(field_info['field'], title=field_info['title'], title_flag=True, resolution='110m', vmin=field_info['limits'][0], vmax=field_info['limits'][1], cmap=field_info['cmap'], 
                     min_lat=-12.5, max_lat=-11.5, min_lon=-75.95, max_lon=-74.67,lat_lines=[-11.6,-11.7,-11.8,-11.9,-12,-12.1,-12.2,-12.3,-12.4],lon_lines=[-74.8,-75,-75.2,-75.4,-75.6,-75.8],
                         colorbar_label=field_info['colorbar_label'], colorbar_flag=True, projection=ccrs.PlateCarree())
        display.plot_range_rings(range_rings=[10,30,50], col='black', ls='-',lw=1)
        plt.plot([-75.29], [-12.04],
             color='black', linewidth=2, marker='o',
             transform=ccrs.Geodetic(),
             )
        plt.text(-75.29, - 12.04, 'SOPHy',
             horizontalalignment='right',
             transform=ccrs.Geodetic())
        
        plt.plot([-75.069], [-11.938],
             color='blue', linewidth=2, marker='o',
             transform=ccrs.Geodetic(),
             )
        plt.text(-75.069, -11.938, 'EMA 1',
             horizontalalignment='right',
             transform=ccrs.Geodetic())
        
        plt.plot([-75.061], [-11.926],
             color='blue', linewidth=2, marker='o',
             transform=ccrs.Geodetic(),
             )
        plt.text(-75.061, -11.926, 'EMA 2',
             horizontalalignment='right',
             transform=ccrs.Geodetic())
        
        plt.plot([-75.05], [-11.910],
             color='blue', linewidth=2, marker='o',
             transform=ccrs.Geodetic(),
             )
        plt.text(-75.05, -11.910, 'Huaytapallana',
             horizontalalignment='left',
             transform=ccrs.Geodetic())

    def init():

        """Some code here
        """  
    
    anim_ppi = animation.FuncAnimation(fig, animate, init_func=init,
                                        frames=np.arange(0, nscans))
    anim_ppi.save(path, writer='imagemagick', fps=2)

def plot_info(variable, time, date, elev):
    
    custom_NWSRef=custom_cmap(20, 'custom_NWSRef', z_colors)
    
    if variable=='Z':
        field='Reflectivity'
        title='Reflectivity '+'- '+date+' '+time+' '+elev+'°'
        limits=-30, 80
        cmap=custom_NWSRef
        colobar_label='Reflectivity(dBZ)'
        
    elif variable=='Zdr':
        field='Differential Reflectivity'
        title='Differential Reflectivity '+'- '+date+' '+time+' '+elev+'°'
        limits=-12, 12
        cmap='pyart_NWSRef'
        colobar_label='Differential Reflectivity(dBZ)'
        
    elif variable=='Kdp':
        field='Specific Differential Phase'
        title='Specific Differential Phase '+'- '+date+' '+time+' '+elev+'°'
        limits=-2, 10
        cmap='pyart_NWSRef'
        colobar_label='Specific Differential Phase'
        
    elif variable=='RhoHV':
        field='Cross Correlation Coefficient'
        title='Cross Correlation Coefficient '+'- '+date+' '+time+' '+elev+'°'
        limits=0, 1.0
        cmap='pyart_NWSRef'
        colobar_label='Cross Correlation Coefficient'
        
    elif variable=='PhiDP':
        field='Differential Phase'
        title='Differential Phase '+'- '+date+' '+time+' '+elev+'°'
        limits=-180, 180
        cmap='pyart_NWSRef'
        colobar_label='Differential Phase'
    
    return  {'field':field,
             'title':title,
             'limits':limits,
             'cmap':cmap,
             'colorbar_label':colobar_label}

def custom_cmap(numcolors, name, colors):
    
    cmap=LinearSegmentedColormap.from_list(name=name, colors=colors, N=numcolors)
    
    return cmap

z_colors = [
    "#000000", # -30
    #"#15191d", # -25
    "#2a323b", # -20
    "#3f4c59", # -15
    #"#556576", # -10
    "#6a7f94", # -5
    "#7f99b2", # 0
    "#00ffff", # 5
    "#007fff", # 10
    "#0000ff", # 15
    "#00ff00", # 20
    "#00bf00", # 25
    "#007f00", # 30
    "#ffff00", # 35
    "#ffbf00", # 40
    "#ff7f00", # 45
    "#ff0000", # 50
    "#bf0000", # 55
    "#7f0000", # 60
    "#fe00fe", # 65
    "#8e59ff", # 70
    "#f0f0f0", # 75
    ]
