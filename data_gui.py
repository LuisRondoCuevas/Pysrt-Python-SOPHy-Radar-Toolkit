# -*- coding: utf-8 -*-
"""
Created on Tue Jan  3 16:49:27 2023

@author: Luis Rondo
"""
import PySimpleGUI as sg
import requests as rq
from bs4 import BeautifulSoup
import re
import os

"""####################################################################
    GUI's
"""
val_list=['reflectivity',
          'spectral-width',
          'zdr',
          'phi-dp',
          'velocity',
          'rho-hv']

day_list=[i for i in range(1,32)]
# Define the window's contents
sg.theme('dark grey 9')
frame_layout = [
                  [sg.Text(size=(55,6), key='-output_window-')],
                  [sg.ProgressBar(100, orientation='h', s=(15,20), style='winnative', border_width=1, k='-PBAR-')],
                  
               ]
layout = [[sg.T('IGP - INAIGEM Tamya Project Data Downloader', font='_ 18', justification='c', expand_x=True)],
          [sg.HSep(pad=(5,10))],
          [sg.Text("Enter database url: ", size =(17, 1))],
          [sg.InputText(key='url'), sg.Button('Apply', key='ok1')],
          #[sg.Text(size=(40,1), key='-pages_data-')],
          
          [sg.Text("Enter the page number: ", size =(17, 1))],
          [sg.InputText(key='page'), sg.Button('Apply', key='ok2')],
          #[sg.Text(size=(60,6), key='-data_available-')],
          
          [sg.Text("Which variable are you looking for: ", size =(25, 1)), sg.VSep(), sg.Text("What day? : ", size =(17, 1))],
          [sg.Combo(val_list, default_value=val_list[0], key='val', size=(13,1)), sg.VSep(pad=(55,1)), sg.Combo(day_list, default_value=day_list[0], key='day', size=(4,1)), sg.VSep(pad=(20,1)), sg.Button('Apply', key='ok3')],
          #[sg.Text(size=(45,2), key='-data_available2-')],
          
          [sg.Text("What file? 1,2 or ... ", size =(17, 1))],
          [sg.InputText(key='file'), sg.Button('Apply', key='ok5')],
         # [sg.Text(size=(40,2), key='-pages_val_data-')],
          
          [sg.Text("Enter the time range (UTC) in a,b format : ", size =(30, 1))],
          [sg.InputText(key='time_range')],
          
          [sg.Text("Enter download folder : ", size =(17, 1))],
          [sg.InputText(key='download_folder'), sg.Button('Download', key='ok6')],
          #[sg.HSep(pad=(65,1))],
          #[sg.ProgressBar(98, orientation='h', s=(15,20), style='winnative', border_width=1, k='-PBAR-')],
          [sg.HSep(pad=(5,10))],
        
          [sg.Frame('Terminal', frame_layout, font='Any 10', title_color='white')],
          
           [sg.Button('Quit', size =(5, 1))]]

# Create the window
#sg.theme('dark grey 9')
window = sg.Window('Data Downloader', layout, no_titlebar=False, size=(580,620))

# Display and interact with the Window using an Event Loop
while True:
    event, values = window.read()    # See if user wants to quit or window was closed
    if event == sg.WINDOW_CLOSED or event == 'Quit':
        break
    elif event == 'ok1':
    # Output a message to the window
        
        if not len(values['url']):
            window['-output_window-'].update('Invalid URL')
        else:
            if values['url'][:75]!='https://www.igp.gob.pe/observatorios/radio-observatorio-jicamarca/database/':
                window['-output_window-'].update('Invalid URL')
            else:
                
                url=values['url']
                url_aux=url[22:75]+'organization/tamya\?' #just for search
                url_aux2=url[:75]+'organization/tamya'
                url_aux1=url[:75]+'organization/tamya?page=1'
            
                req=rq.get(url_aux1)
                soup = BeautifulSoup(req.content, 'html.parser')
            
                dir_pages=[]
                for link in soup.findAll('a', attrs={'href': re.compile(url_aux)}):
                    file=link.get('href')
                    if not file in dir_pages:
                        dir_pages.append(file)
            
                num_pages_str=[num[77:79] for num in dir_pages]
                num_pages_int=[int(num) for num in num_pages_str]
                max_pages=max(num_pages_int)    
                
                window['-output_window-'].update('There are ' + str(max_pages) + " pages of data")
        
    elif event=='ok2':
        
        page=values['page']

        url2=url_aux2+'?page='+page
        req=rq.get(url2)
        soup = BeautifulSoup(req.content, 'html.parser')
        
        z_available_days=[]
        w_available_days=[]
        zdr_available_days=[]
        phi_available_days=[]
        vr_available_days=[]
        rho_available_days=[]
        
        for link in soup.findAll('a', attrs={'href': re.compile("/observatorios/radio-observatorio-jicamarca/database/dataset/sophy-reflectivity")}):
            file=link.get('href')
            if not file in z_available_days:
                z_available_days.append(file)
        
        for link in soup.findAll('a', attrs={'href': re.compile("/observatorios/radio-observatorio-jicamarca/database/dataset/sophy-spectral-width")}):
            file=link.get('href')
            if not file in w_available_days:
                w_available_days.append(file)
                
        for link in soup.findAll('a', attrs={'href': re.compile("/observatorios/radio-observatorio-jicamarca/database/dataset/sophy-zdr")}):
            file=link.get('href')
            if not file in zdr_available_days:
                zdr_available_days.append(file)
                
        for link in soup.findAll('a', attrs={'href': re.compile("/observatorios/radio-observatorio-jicamarca/database/dataset/sophy-phi-dp")}):
            file=link.get('href')
            if not file in phi_available_days:
                phi_available_days.append(file)
                
        for link in soup.findAll('a', attrs={'href': re.compile("/observatorios/radio-observatorio-jicamarca/database/dataset/sophy-velocity")}):
            file=link.get('href')
            if not file in vr_available_days:
                vr_available_days.append(file)
                
        for link in soup.findAll('a', attrs={'href': re.compile("/observatorios/radio-observatorio-jicamarca/database/dataset/sophy-rho-hv")}):
            file=link.get('href')
            if not file in rho_available_days:
                rho_available_days.append(file)
        
        dic_val_links={val_list[0]:z_available_days,
                      val_list[1]:w_available_days,
                      val_list[2]:zdr_available_days,
                      val_list[3]:phi_available_days,
                      val_list[4]:vr_available_days,
                      val_list[5]:rho_available_days}
        dic_val_lim={val_list[0]:(80,82),
                      val_list[1]:(82,84),
                      val_list[2]:(71,73),
                      val_list[3]:(74,76),
                      val_list[4]:(76,78),
                      val_list[5]:(74,76)} 
        dic_val_datelimit={val_list[0]:80,
                           val_list[1]:82,
                           val_list[2]:71,
                           val_list[3]:74,
                           val_list[4]:76,
                           val_list[5]:74}
        
        z_num=len(z_available_days)-1
        w_num=len(w_available_days)-1
        zdr_num=len(zdr_available_days)-1
        phi_num=len(phi_available_days)-1
        vr_num=len(vr_available_days)-1
        rho_num=len(rho_available_days)-1
        
        window['-output_window-'].update('  '+z_available_days[0][67:79]+'     available   from  '+z_available_days[z_num][80:91]+' to '+z_available_days[0][80:91]+' in page '+page+'\n'+
                                          w_available_days[0][67:81]+' available   from  '+w_available_days[w_num][82:93]+' to '+w_available_days[0][82:93]+' in page '+page+'\n'+
                                          '     '+zdr_available_days[0][67:70]+'           available   from   '+zdr_available_days[zdr_num][71:82]+' to '+zdr_available_days[0][71:82]+' in page '+page+'\n'+
                                          '   '+phi_available_days[0][67:73]+'         available   from   '+phi_available_days[phi_num][74:85]+' to '+phi_available_days[0][74:85]+' in page '+page+'\n'+
                                          '  '+vr_available_days[0][67:75]+'        available   from   '+vr_available_days[vr_num][76:87]+' to '+vr_available_days[0][76:87]+' in page '+page+'\n'+
                                          '   '+rho_available_days[0][67:73]+'         available   from   '+rho_available_days[rho_num][74:85]+' to '+rho_available_days[0][74:85]+' in page '+page)
        
    elif event=='ok3':
        
        val=values['val']
        days_of_val=[int(num[dic_val_lim[val][0]:dic_val_lim[val][1]]) for num in dic_val_links[val]]
        
        day=int(values['day'])
        index_of_days=[i for i,x in enumerate(days_of_val) if x==day]
        lim=dic_val_datelimit[val] #to show folder date available
        lim2=lim+26 #to extract max value in dir_pag
        
        output_text_list=[str(i+1)+') '+val+' folder available from '+dic_val_links[val][index_of_days[i]][lim:lim+11]+' at '+dic_val_links[val][index_of_days[i]][lim+12:lim+21] for i in range(len(index_of_days))]
        output_text=''
        
        for j in range(len(output_text_list)):
            
            output_text=output_text+output_text_list[j]+'\n'
     
        window['-output_window-'].update(output_text)
            
    elif event=='ok5':
        
        #window['-output_window-'].update('Extracting details from data ... ')
        if len(index_of_days)>1:
            ind=int(values['file'])
            indx=index_of_days[ind-1]
        else:
            indx=index_of_days[0]
        
        url_aux3=url[:75]+dic_val_links[val][indx][53:]
        url_aux4=url[22:75]+dic_val_links[val][indx][53:]+'\?page='
        
        search_keywords={'reflectivity': ['e4.0_z.hdf5$',
                                         'e6.0_z.hdf5$',
                                         'a70.0_z.hdf5$'],
                        'spectral-width':['e4.0_w.hdf5$',
                                         'e6.0_w.hdf5$',
                                         'a70.0_w.hdf5$'],
                        'zdr':['e4.0_d.hdf5$',
                               'e6.0_d.hdf5$',
                               'a70.0_d.hdf5$'],
                        'phi-dp':['e4.0_p.hdf5$',
                                  'e6.0_p.hdf5$',
                                  'a70.0_p.hdf5$'],
                        'velocity':['e4.0_v.hdf5$',
                                  'e6.0_v.hdf5$',
                                  'a70.0_v.hdf5$'],
                        'rho-hv':['e4.0_r.hdf5$',
                                  'e6.0_r.hdf5$',
                                  'a70.0_r.hdf5$']}
        
        req=rq.get(url_aux3)
        soup = BeautifulSoup(req.content, 'html.parser')
        dir_pag=[]
        
        for link in soup.findAll('a', attrs={'href': re.compile(url_aux4)}):
            file=link.get('href')
            if not file in dir_pag:
                dir_pag.append(file)
            
        #print(dir_pag)
        num_pag_int=[int(num[lim2:lim2+2]) for num in dir_pag]
        #print(num_pag_int)
        
        if num_pag_int:
            max_pag=max(num_pag_int)
        else:
            max_pag=1
                   
        #window['-output_window-'].update('There are '+str(max_pag)+' pages in '+val+' at '+dic_val_links[val][indx][lim+12:lim+21]+' file')      
        pags=1,max_pag 
        num_pags=pags[1]-pags[0]+1
        
        for i in range(num_pags):
    
            page=str(i+pags[0])
            url=url_aux3+'?page='+page
            req=rq.get(url)
            soup = BeautifulSoup(req.content, 'html.parser')
    
            if page==str(pags[0]):
                ppi_z_e4_lst=[]
                ppi_z_e6_lst=[]
                rhi_z_a70_lst=[]
    
            for link in soup.findAll('a', attrs={'href': re.compile(search_keywords[val][0])}):
                file=link.get('href')
                ppi_z_e4_lst.append(file)
    
            for link in soup.findAll('a', attrs={'href': re.compile(search_keywords[val][1])}):
                file=link.get('href')
                ppi_z_e6_lst.append(file)
    
            for link in soup.findAll('a', attrs={'href': re.compile(search_keywords[val][2])}):
                file=link.get('href')
                rhi_z_a70_lst.append(file) 
        
        dic_links={0:ppi_z_e4_lst,
                   1:ppi_z_e6_lst,
                   2:rhi_z_a70_lst}
        
        m=len(dic_links[0])-1
        window['-output_window-'].update(val+' data available since '+dic_links[0][0][190:192]+':'+dic_links[0][0][192:194]+':'+dic_links[0][0][194:196]+' to '+dic_links[0][m][190:192]+':'+dic_links[0][m][192:194]+':'+dic_links[0][m][194:196]+ ' hrs')
        
    elif event=='ok6':
        
        time_rng=tuple([eval(val) for val in values['time_range'].split(',')])
        
        dic_links_update=[]
        for t in range(len(dic_links)):
            list_aux=[link for link in dic_links[t] if int(link[190:192])>=time_rng[0] and int(link[190:192])<=time_rng[1]]
            dic_links_update.append(list_aux)
        
        absolute_path=values['download_folder']
        os.chdir(absolute_path)
        #print('New working directory is: ', os.getcwd())
        step_init=0
        
        for j in range(len(dic_links_update)):
            for k in range(len(dic_links_update[j])):
                
                url_aux5=dic_links_update[j][k]
                local_filename=url_aux5.split('/')[-1]
                r = rq.get(url_aux5, allow_redirects=True)
                with open(local_filename, 'wb') as fd:
                    fd.write(r.content)
                
                step=100/(len(dic_links_update[0])+len(dic_links_update[1])+len(dic_links_update[2]))
                step_init=step_init+step
                window['-PBAR-'].update(step_init)
                window['-output_window-'].update('Downloading ...'+str(round(step_init,1))+' %')
        
        window['-output_window-'].update('Download complete ... !') 

# Finish up by removing from the screen
window.close()


