#!/usr/bin/env python
# coding: utf-8

"""
Created on Mon Sep 26 10:02:52 2022

@author: Jose Rondo Cuevas
"""

from pyart.config import get_metadata, get_field_name
import numpy as np
import glob

def est_rain_rate_z(radar, alpha, beta, refl_field, rr_field):
    """
    Estimates rainfall rate from reflectivity using a power law.
    Parameters
    ----------
    radar : Radar
        Radar object.
    alpha, beta : floats, optional
        Factor (alpha) and exponent (beta) of the power law.
    refl_field : str, optional
        Name of the reflectivity field to use.
    rr_field : str, optional
        Name of the rainfall rate field.
    Returns
    -------
    rain : dict
        Field dictionary containing the rainfall rate.
    Reference
    ---------
    
    """
    # parse the field parameters
    if refl_field is None:
        refl_field = get_field_name('Reflectivity')
    if rr_field is None:
        rr_field = get_field_name('radar_estimated_rain_rate')

    radar.check_field_exists(refl_field)
    refl = radar.fields[refl_field]['data']

    rr_data = alpha*np.ma.power(refl, beta)

    rain = get_metadata(rr_field)
    rain['data'] = rr_data

    return rain

def est_rain_rate_kdp(radar, alpha=15.1, beta=0.92, kdp_field=None,
                      rr_field=None):
    """
    Estimates rainfall rate from kdp using alpha power law.
    Parameters
    ----------
    radar : Radar
        Radar object.
    alpha, beta : floats, optional
        Factor (alpha) and exponent (beta) of the power law. If not set the
        factors are going to be determined according to the radar frequency.
    kdp_field : str, optional
        Name of the specific differential phase field to use.
    rr_field : str, optional
        Name of the rainfall rate field.
    Returns
    -------
    rain : dict
        Field dictionary containing the rainfall rate.
    Reference
    ---------
    Figueras et al. Long-term monitoring of French polarimetric radar data
    quality and evaluation of several polarimetric quantitative precipitation
    estimators in ideal conditions for operational implementation at C-band.
    Quarterly Journal of the Royal Meteorological Society. 2012.
    https://doi.org/10.1002/qj.1934
    """
    # select the coefficients as alpha function of frequency band
    #if alpha is None or beta is None:
    #    # assign coefficients according to radar frequency
    #    if freq is not None:
    #        alpha, beta = _get_coeff_rkdp(freq)
    #    else:
    #        alpha, beta = _coeff_rkdp_table()['X']
    #        warn('Radar frequency unknown. '
    #             + 'Default coefficients for X band will be applied.')

    # parse the field parameters
    if kdp_field is None:
        kdp_field = get_field_name('specific_differential_phase')
    if rr_field is None:
        rr_field = get_field_name('radar_estimated_rain_rate')

    radar.check_field_exists(kdp_field)
    kdp = radar.fields[kdp_field]['data']

    # kdp[kdp < 0] = 0.
    rr_data = alpha*np.ma.power(kdp, beta)

    rain = get_metadata(rr_field)
    rain['data'] = rr_data

    return rain

def est_rain_rate_hybrid(radar, alphaT=9.6046, betaz=0.22, betazdr=-0.017,
                       betakdp=0.624, refl_field=None, refldiff_field=None,
                       kdp_field=None, rr_field=None):
    """
    Estimates rainfall rate from a blending of power law r-kdp and r-z
    relations.
    Parameters
    ----------
    radar : Radar
        Radar object.
    alphaT: float, optional
        Factor (alphaT) of the entire R(Z,Zdr,Kdr) power law
    betaz : floats, optional
        Exponent (beta) of z in the power law.
    betazdr : floats, optional
        Exponent (beta) of zdr in the power law.
    betakdp : floats, optional
        Exponent (beta) of kdp in the power law.
        If not set the factors are going to be determined according
        to the radar frequency.
    refl_field : str, optional
        Name of the reflectivity field to use.
    refldiff_field : str, optional
        Name of the differential reflectivity field to use.
    kdp_field : str, optional
        Name of the specific differential phase field to use.
    rr_field : str, optional
        Name of the rainfall rate field.

    Returns
    -------
    rain_main : dict
        Field dictionary containing the rainfall rate.
    """
    # parse the field parameters
    if refl_field is None:
        refl_field = get_field_name('Reflectivity')
    if refldiff_field is None:
        refl_field = get_field_name('Differential_Reflectivity')
    if kdp_field is None:
        kdp_field = get_field_name('specific_differential_phase')
    if rr_field is None:
        rr_field = get_field_name('radar_estimated_rain_rate')
        
    radar.check_field_exists(refl_field)
    Z = radar.fields[refl_field]['data']
    radar.check_field_exists(refldiff_field)
    Zdr = radar.fields[refldiff_field]['data']
    radar.check_field_exists(kdp_field)
    kdp = radar.fields[kdp_field]['data']
    
    rr_data = alphaT*np.ma.power(Z, betaz)*np.ma.power(Zdr, betazdr)*np.ma.power(kdp, betakdp)
    
    rain = get_metadata(rr_field)
    rain['data'] = rr_data

    return rain

def est_rain_rate_z_per_hour(method, data):
    
    rr_acu=0
    for i in range(len(data[0])):
        
        if method=='Z':
            
            rr_data = 0.228*np.ma.power(data[0][i,:,:], 0.411)
            
        elif method=='Kdp':
            
            rr_data = 15.1*np.ma.power(data[2][i,:,:], 0.92)
            
        elif method=='hybrid':
            
            rr_data = 9.6046*np.ma.power(data[0][i,:,:], 0.22)*np.ma.power(data[1][i,:,:], -0.017)*np.ma.power(data[2][i,:,:], 0.624)
            
        rr_acu+=rr_data
        
    return rr_acu

def data_for_qpe(data_z,data_zdr,data_rho,data_kdp,aci,rng,path):
    
    z_data0=average_zone(data_z,aci, rng)
    zdr_data0=average_zone(data_zdr, aci, rng)
    rho_data0=average_zone(data_rho, aci, rng)
    kdp_data0=average_zone(data_kdp, aci, rng)
    
    z_data=time_annotation(z_data0, path)
    zdr_data=time_annotation(zdr_data0, path)
    rho_data=time_annotation(rho_data0, path)
    kdp_data=time_annotation(kdp_data0, path)
    
    return z_data, zdr_data, rho_data, kdp_data
    
    
def average_zone(data, aci, rng):
    data_aux=[]
    aux=[]
    for k in range(len(data)):
        for i in range(len(data[k][:,0])):
           for j in range(len(data[k][0,:])):
               if i>=aci[0] and i<=aci[1] and j>=rng[0] and j<=rng[1]:
                   if not np.isnan(data[k][i,j]):
                       aux.append(data[k][i,j])
        
        if len(aux)>5:
            mean=sum(aux)/len(aux)
            #if mean > 11:
            data_aux.append(mean)
            #else:
            #    data.append(0)
        else:
            data_aux.append(np.nan)
        aux.clear()
        
    return data_aux

def time_annotation(data, path):
    
    #path = glob.glob(path)
    aux_date=[]
    
    for count, value in enumerate(data, start=1):
        time=int(path[count-1].split('_')[-3])-50000
        aux_date.append(str(time))
        
    dic={'val':data,
        'time':aux_date}
    
    return dic
                
            
            