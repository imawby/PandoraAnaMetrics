#!/usr/bin/env python
# coding: utf-8

# <div class="alert alert-block alert-info" style="font-size: 18px;">
#     Imports
# </div>

# In[ ]:


import numpy as np
import uproot
import awkward as ak
import matplotlib.pyplot as plt
import os
import Signal
import Selection
import Plots
import Definitions


# <div class="alert alert-block alert-info" style="font-size: 18px;">
#     Get stuff from file
# </div>

# In[ ]:

file = uproot.open("/exp/dune/data/users/imawby/warwickWorkshop/shower_HD_LBL/ccnu_shower_HD_LBL.root")
tree = file['ccnuselection/ccnusel']
#branches = tree.arrays() #POT branch makes this crash?


# In[ ]:


IS_HD = True


# In[ ]:


#print(tree.keys())


# In[ ]:


nusel_branches = tree.arrays(['Run', 'SubRun', 'Event', 'BeamPdg', 'NuPdg', 'NC', 'TargetZ', 
                              'NuX', 'NuY', 'NuZ', 'Enu', 'OscProb',
                              'NumuRecoENu', 'NumuRecoMomLep', 'NumuRecoEHad', 'NueRecoENu', 'NueRecoEHad', 'RecoTrackRecoContained',
                              'RecoNuVtxX', 'RecoNuVtxY', 'RecoNuVtxZ',
                              'CVNResultNue', 'CVNResultNumu',
                              'RecoPFPTruePDG', 'RecoPFPTrackShowerScore',
                              'RecoTrackPandizzleVar', 'SelTrackPandizzleIndex',
                              'SelPandizzleTrackContained', 'SelPandizzleTrackRecoMom', 'SelPandizzleTrackNumuEnu', 'SelPandizzleTrackNumuEHad',
                              'SelIvysaurusTrackContained', 'SelIvysaurusTrackRecoMom', 'SelIvysaurusTrackNumuEnu', 'SelIvysaurusTrackNumuEHad',
                              'SelShowerEnhancedPandrizzleScore', 'SelShowerBackupPandrizzleScore',
                              'SelPandrizzleShowerNueEnu', 'SelPandrizzleShowerNueEHad',
                              'SelTrackPandizzleScore', 'SelTrackIvysaurusScore', 'SelShowerIvysaurusScore',
                              'SelIvysaurusShowerNueEnu', 'SelIvysaurusShowerNueEHad',
                              'RecoShowerEnhancedPandrizzleScore', 'RecoShowerBackupPandrizzleScore', 'SelShowerPandrizzleIndex', 
                              'ProjectedPOTWeight'], library='ak')


# In[ ]:


root_dir = os.environ["PLOT_DIR"]

if not os.path.isdir(f'{root_dir}/Plots/') :
    os.makedirs(f'{root_dir}/Plots/')

signal_plot_dir = f'{root_dir}/Plots/Signal/'
if not os.path.isdir(f'{signal_plot_dir}') :
    os.makedirs(f'{signal_plot_dir}')

cvn_plot_dir = f'{root_dir}/Plots/CVNSelection/'
if not os.path.isdir(f'{cvn_plot_dir}') :
    os.makedirs(f'{cvn_plot_dir}')

izzle_plot_dir = f'{root_dir}/Plots/IzzleSelection/'
if not os.path.isdir(f'{izzle_plot_dir}') :
    os.makedirs(f'{izzle_plot_dir}')

ivysaurus_plot_dir = f'{root_dir}/Plots/IvysaurusSelection/'
if not os.path.isdir(f'{ivysaurus_plot_dir}') :
    os.makedirs(f'{ivysaurus_plot_dir}')    


# <div class="alert alert-block alert-info" style="font-size: 18px;">
#     Add selected track/shower pandizzle/pandrizzle scores, and reco energy
# </div>

# In[ ]:


IntShwEnergy = Definitions.IntShwEnergy_HD if IS_HD else Definitions.IntShwEnergy_VD
GradShwEnergy = Definitions.GradShwEnergy_HD if IS_HD else Definitions.GradShwEnergy_VD
IntNuEHadEn = Definitions.IntNuEHadEn_HD if IS_HD else Definitions.IntNuEHadEn_VD
GradNuEHadEn = Definitions.GradNuEHadEn_HD if IS_HD else Definitions.GradNuEHadEn_VD

for pid_string in ['Pandrizzle', 'Ivysaurus'] :

    enu_string = f'Sel{pid_string}ShowerNueEnu'
    ehad_string = f'Sel{pid_string}ShowerNueEHad'
    
    nue_electron_corrected = nusel_branches[enu_string] - nusel_branches[ehad_string]
    nue_electron_corrected = ak.where(nusel_branches[enu_string] < -990, -999.0, (nue_electron_corrected - IntShwEnergy) / GradShwEnergy) 
    # Correct hadron
    nue_had_corrected = nusel_branches[ehad_string]
    nue_had_corrected = ak.where(nusel_branches[enu_string] < -990, -999.0, (nue_had_corrected - IntNuEHadEn) / GradNuEHadEn) 
    # Add
    nue_corrected = nue_electron_corrected + nue_had_corrected
    nue_corrected = ak.where(nusel_branches[enu_string] < -990, -999.0, nue_corrected)
        
    nusel_branches = ak.with_field(
        nusel_branches,
        nue_corrected,
        f'Corrected{pid_string}NueRecoE'
    )


# In[ ]:


IntTrkMomRange = Definitions.IntTrkMomRange_HD if IS_HD else Definitions.IntTrkMomRange_VD
GradTrkMomRange = Definitions.GradTrkMomRange_HD if IS_HD else Definitions.GradTrkMomRange_VD
IntTrkMomMCS = Definitions.IntTrkMomMCS_HD if IS_HD else Definitions.IntTrkMomMCS_VD
GradTrkMomMCS = Definitions.GradTrkMomMCS_HD if IS_HD else Definitions.GradTrkMomMCS_VD
IntNuMuHadEnCont = Definitions.IntNuMuHadEnCont_HD if IS_HD else Definitions.IntNuMuHadEnCont_VD
GradNuMuHadEnCont = Definitions.GradNuMuHadEnCont_HD if IS_HD else Definitions.GradNuMuHadEnCont_VD
IntNuMuHadEnExit = Definitions.IntNuMuHadEnExit_HD if IS_HD else Definitions.IntNuMuHadEnExit_VD
GradNuMuHadEnExit = Definitions.GradNuMuHadEnExit_HD if IS_HD else Definitions.GradNuMuHadEnExit_VD

def ConvertMuonMomToEnergy(muon_mom_array) :
    muon_mass = 0.1056583745
    jam = np.sqrt((muon_mom_array * muon_mom_array) + (muon_mass * muon_mass))
    jam = ak.where(muon_mom_array < -990, -999.0, jam)
    return jam

for pid_string in ['Pandizzle', 'Ivysaurus'] :

    enu_string = f'Sel{pid_string}TrackNumuEnu'
    mom_string = f'Sel{pid_string}TrackRecoMom'
    contained_string = f'Sel{pid_string}TrackContained'
    ehad_string = f'Sel{pid_string}TrackNumuEHad'
    
    # Correct muon
    numu_muon_mom_corrected = nusel_branches[mom_string]
    numu_muon_mom_corrected = ak.where(nusel_branches[contained_string] == 1, (numu_muon_mom_corrected - IntTrkMomRange) / GradTrkMomRange , numu_muon_mom_corrected) #contained
    numu_muon_mom_corrected = ak.where(nusel_branches[contained_string] == 0, (numu_muon_mom_corrected - IntTrkMomMCS) / GradTrkMomMCS , numu_muon_mom_corrected)    #uncontained
    numu_muon_mom_corrected = ak.where(nusel_branches[enu_string] < -990, -999.0, numu_muon_mom_corrected)
    numu_muon_corrected = ConvertMuonMomToEnergy(numu_muon_mom_corrected)
    # Correct hadron
    numu_had_corrected = nusel_branches[ehad_string]
    numu_had_corrected = ak.where(nusel_branches[contained_string] == 1, (numu_had_corrected - IntNuMuHadEnCont) / GradNuMuHadEnCont , numu_had_corrected)  #contained
    numu_had_corrected = ak.where(nusel_branches[contained_string] == 0, (numu_had_corrected - IntNuMuHadEnExit) / GradNuMuHadEnExit , numu_had_corrected) #uncontained
    numu_had_corrected = ak.where(nusel_branches[enu_string] < -990, -999.0, numu_had_corrected)
    # Add
    numu_corrected = numu_muon_corrected + numu_had_corrected
    numu_corrected = ak.where(nusel_branches[enu_string] < -990, -999.0, numu_corrected)

    nusel_branches = ak.with_field(
        nusel_branches,
        numu_corrected,
        f'Corrected{pid_string}NumuRecoE'
    )


# <div class="alert alert-block alert-info" style="font-size: 18px;">
#     Let's look at signal
# </div>

# In[ ]:


# CCnue
signal_CC_nue_flav_mask = Signal.IsCCNueFlavourSignal(nusel_branches)
outoffv_CC_nue_flav_mask = Signal.IsCCNueFlavourOutOfFV(nusel_branches)
# CCnumu
signal_CC_numu_flav_mask = Signal.IsCCNumuFlavourSignal(nusel_branches)
outoffv_CC_numu_flav_mask = Signal.IsCCNumuFlavourOutOfFV(nusel_branches)
# CCnutau
CC_nutau_flav_mask = Signal.IsCCNutauFlavour(nusel_branches)
# NC
NC_mask = Signal.IsNC(nusel_branches)
# Other
other_mask = (~signal_CC_nue_flav_mask) & (~outoffv_CC_nue_flav_mask) & (~signal_CC_numu_flav_mask) & (~outoffv_CC_numu_flav_mask) & (~CC_nutau_flav_mask) & (~NC_mask)

# Class masks (see Plots.py)
class_masks = [signal_CC_nue_flav_mask, outoffv_CC_nue_flav_mask, signal_CC_numu_flav_mask, outoffv_CC_numu_flav_mask, CC_nutau_flav_mask, NC_mask, other_mask]


# In[ ]:


fig, ax = plt.subplots(ncols=2, nrows=1, figsize=(13, 6))
Plots.PlotEnergySpectrumDecomposition(nusel_branches, 'Enu', class_masks, signal_CC_numu_flav_mask, fig, ax[0], title='CCnumu Signal Events')
plt.close(fig)                    
fig.savefig(f'{signal_plot_dir}/CCNumuSignal.pdf', bbox_inches='tight') 

fig, ax = plt.subplots(ncols=2, nrows=1, figsize=(13, 6))
Plots.PlotEnergySpectrumDecomposition(nusel_branches, 'Enu', class_masks, signal_CC_nue_flav_mask, fig, ax[0], title='CCnue Signal Events')
plt.close(fig)                    
fig.savefig(f'{signal_plot_dir}/CCNueSignal.pdf', bbox_inches='tight') 


# <div class="alert alert-block alert-info" style="font-size: 18px;">
#     Perform selection - CVN
# </div>

# In[ ]:


cvn_sel_CC_nue_mask = Selection.PassCCNueSelection_CVN(nusel_branches)
cvn_sel_CC_numu_mask = Selection.PassCCNumuSelection_CVN(nusel_branches)


# In[ ]:


fig, ax = plt.subplots(ncols=2, nrows=1, figsize=(13, 6))
Plots.PlotEnergySpectrumDecomposition(nusel_branches, 'Enu', class_masks, cvn_sel_CC_nue_mask, fig, ax[0], title='CVN Selected CCNue Spectrum')
Plots.PlotEnergySpectrumDecomposition(nusel_branches, 'Enu', class_masks, cvn_sel_CC_numu_mask, fig, ax[1], title='CVN Selected CCNumu Spectrum')
plt.close(fig)                    
fig.savefig(f'{cvn_plot_dir}/CVNSelection_TrueNuEnergy.pdf', bbox_inches='tight') 

#fig, ax = plt.subplots(ncols=2, nrows=1, figsize=(13, 6))
#Plots.PlotEnergySpectrumDecomposition(nusel_branches, 'CorrectedNueRecoE', class_masks, cvn_sel_CC_nue_mask, fig, ax[0], title='CVN Selected CCNue Spectrum')
#Plots.PlotEnergySpectrumDecomposition(nusel_branches, 'CorrectedNumuRecoE', class_masks, cvn_sel_CC_numu_mask, fig, ax[1], title='CVN Selected CCNumu Spectrum')

fig, ax = plt.subplots(ncols=2, nrows=1, figsize=(13, 6))
Plots.PlotSelectionMetrics(nusel_branches, signal_CC_nue_flav_mask, cvn_sel_CC_nue_mask, fig, ax[0], title='CVN CCnue selection metrics')
Plots.PlotSelectionMetrics(nusel_branches, signal_CC_numu_flav_mask, cvn_sel_CC_numu_mask, fig, ax[1], title='CVN CCnumu selection metrics')
plt.close(fig)                    
fig.savefig(f'{cvn_plot_dir}/CVNSelection_Metrics.pdf', bbox_inches='tight') 


# <div class="alert alert-block alert-info" style="font-size: 18px;">
#     Perform selection - Pandizzle/Pandrizzle
# </div>

# In[ ]:


izzle_sel_CC_nue_mask = Selection.PassCCNuePandrizzleSelection(nusel_branches)
izzle_sel_CC_numu_mask = Selection.PassCCNumuPandizzleSelection(nusel_branches)


# In[ ]:


fig, ax = plt.subplots(ncols=2, nrows=1, figsize=(13, 6))
Plots.PlotEnergySpectrumDecomposition(nusel_branches, 'Enu', class_masks, izzle_sel_CC_nue_mask, fig, ax[0], title='Izzle Selected CCNue Spectrum')
Plots.PlotEnergySpectrumDecomposition(nusel_branches, 'Enu', class_masks, izzle_sel_CC_numu_mask, fig, ax[1], title='Izzle Selected CCNumu Spectrum')
plt.close(fig)                    
fig.savefig(f'{izzle_plot_dir}/IzzleSelection_TrueNuEnergy.pdf', bbox_inches='tight') 


fig, ax = plt.subplots(ncols=2, nrows=1, figsize=(13, 6))
Plots.PlotEnergySpectrumDecomposition(nusel_branches, 'CorrectedPandrizzleNueRecoE', class_masks, izzle_sel_CC_nue_mask, fig, ax[0], title='Izzle Selected CCNue Spectrum')
Plots.PlotEnergySpectrumDecomposition(nusel_branches, 'CorrectedPandizzleNumuRecoE', class_masks, izzle_sel_CC_numu_mask, fig, ax[1], title='Izzle Selected CCNumu Spectrum')
plt.close(fig)                    
fig.savefig(f'{izzle_plot_dir}/IzzleSelection_RecoNuEnergy.pdf', bbox_inches='tight') 

fig, ax = plt.subplots(ncols=2, nrows=1, figsize=(13, 6))
Plots.PlotSelectionMetrics(nusel_branches, signal_CC_nue_flav_mask, izzle_sel_CC_nue_mask, fig, ax[0], title='Izzle CCnue selection metrics')
Plots.PlotSelectionMetrics(nusel_branches, signal_CC_numu_flav_mask, izzle_sel_CC_numu_mask, fig, ax[1], title='Izzle CCnumu selection metrics')
plt.close(fig)                    
fig.savefig(f'{izzle_plot_dir}/IzzleSelection_Metrics.pdf', bbox_inches='tight') 


# In[ ]:


#Plots.GetSelectionMetrics(nusel_branches, signal_CC_nue_flav_mask, izzle_sel_CC_nue_mask)


# <div class="alert alert-block alert-info" style="font-size: 18px;">
#     Perform selection - Ivysaurus
# </div>

# In[ ]:


ivy_sel_CC_nue_mask = Selection.PassCCNueIvysaurusSelection(nusel_branches)
ivy_sel_CC_numu_mask = Selection.PassCCNumuIvysaurusSelection(nusel_branches)


# In[ ]:


fig, ax = plt.subplots(ncols=2, nrows=1, figsize=(13, 6))
Plots.PlotEnergySpectrumDecomposition(nusel_branches, 'Enu', class_masks, ivy_sel_CC_nue_mask, fig, ax[0], title='Ivy Selected CCNue Spectrum')
Plots.PlotEnergySpectrumDecomposition(nusel_branches, 'Enu', class_masks, ivy_sel_CC_numu_mask, fig, ax[1], title='Ivy Selected CCNumu Spectrum')
plt.close(fig)                    
fig.savefig(f'{ivysaurus_plot_dir}/IvysaurusSelection_TrueNuEnergy.pdf', bbox_inches='tight') 

fig, ax = plt.subplots(ncols=2, nrows=1, figsize=(13, 6))
Plots.PlotEnergySpectrumDecomposition(nusel_branches, 'CorrectedIvysaurusNueRecoE', class_masks, ivy_sel_CC_nue_mask, fig, ax[0], title='Ivy Selected CCNue Spectrum')
Plots.PlotEnergySpectrumDecomposition(nusel_branches, 'CorrectedIvysaurusNumuRecoE', class_masks, ivy_sel_CC_numu_mask, fig, ax[1], title='Ivy Selected CCNumu Spectrum')
plt.close(fig)                    
fig.savefig(f'{ivysaurus_plot_dir}/IvysaurusSelection_RecoNuEnergy.pdf', bbox_inches='tight') 

fig, ax = plt.subplots(ncols=2, nrows=1, figsize=(13, 6))
Plots.PlotSelectionMetrics(nusel_branches, signal_CC_nue_flav_mask, ivy_sel_CC_nue_mask, fig, ax[0], title='Ivy CCnue selection metrics')
Plots.PlotSelectionMetrics(nusel_branches, signal_CC_numu_flav_mask, ivy_sel_CC_numu_mask, fig, ax[1], title='Ivy CCnumu selection metrics')
plt.close(fig)                    
fig.savefig(f'{ivysaurus_plot_dir}/IvysaurusSelection_Metrics.pdf', bbox_inches='tight') 


# In[ ]:


#Plots.GetSelectionMetrics(nusel_branches, signal_CC_nue_flav_mask, ivy_sel_CC_nue_mask)
