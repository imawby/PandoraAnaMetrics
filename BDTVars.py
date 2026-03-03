#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import numpy as np
import uproot
import awkward as ak
import matplotlib.pyplot as plt
import Plots
import os

# In[ ]:


class PlotVar :
    def __init__(self, var_name, input_type_name, x_label, range, n_bins):
        self.var_name = var_name
        self.input_type_name = input_type_name
        self.x_label = x_label
        self.range = range
        self.n_bins = n_bins


# In[ ]:


def PlotVariable(input_array, plot_var, ax, color, label, show_under_over_flow=False) :

    if (show_under_over_flow) :
        input_array[input_array < plot_var.range[0]] = plot_var.range[0]
        input_array[input_array > plot_var.range[1]] = plot_var.range[1]
    
    n_entries = input_array.shape[0]
    hist_counts, bin_edges = np.histogram(input_array, bins=plot_var.n_bins, range=plot_var.range)
    hist_fraction = hist_counts / n_entries
    
    # Plot with error == sqrt(n_i)/N
    hist_error = np.sqrt(hist_counts) / n_entries
    bin_centers = 0.5 * (bin_edges[:-1] + bin_edges[1:])    
    ax.step(bin_centers, hist_fraction, where='mid', color=color, linewidth=1, label=f'{label}')
    
    ax.fill_between(bin_centers,hist_fraction,step='mid',color=color,alpha=0.3)
    ax.errorbar(bin_centers, hist_fraction, yerr=hist_error, fmt='none', ecolor=color, capsize=2)
    ax.legend()

#####################################################################################################################
#####################################################################################################################

def PlotSignalBackgroundVar(flattened_branch, signal_mask, background_mask, plot_var, ax, x_label='', title='', show_under_over_flow=False) :
    signal_var = flattened_branch[signal_mask]
    background_var = flattened_branch[background_mask]

    PlotVariable(signal_var, plot_var, ax, 'blue', 'signal', show_under_over_flow)
    PlotVariable(background_var, plot_var, ax, 'red', 'background', show_under_over_flow)
    
    ax.set_title(title)
    ax.set_xlabel(x_label)
    ax.set_ylabel(f'Fraction of {plot_var.input_type_name}')
    ax.grid(True)
    ax.tick_params(labelbottom=True, bottom=True, labelleft=True, left=True)
    ax.legend()


# <div class="alert alert-block alert-info" style="font-size: 18px;">
#     Get stuff from file
# </div>

# In[ ]:

file = uproot.open("/exp/dune/data/users/imawby/warwickWorkshop/shower_HD_LBL/ccnu_shower_HD_LBL.root")
tree = file['ccnuselection/ccnusel']


# In[ ]:


#tree.keys()


# In[ ]:


nusel_branches = tree.arrays(['Run', 'SubRun', 'Event', 
                              'RecoPFPTruePDG', 'RecoPFPTruePrimary', 'RecoPFPRecoCompleteness', 'RecoPFPRecoHitPurity',
                              'RecoPFPIsPrimary', 'RecoPFPTrackShowerScore',
                              'RecoTrackDeflecAngleSD', 'RecoTrackLength',
                              'RecoTrackdEdxStart', 'RecoTrackdEdxEnd','RecoTrackdEdxEndRatio',
                              'RecoTrackMichelNHits', 'RecoTrackMichelElectronMVA', 'RecoTrackMichelRecoEnergyPlane2',
                              'RecoTrackEvalRatio', 'RecoTrackConcentration', 'RecoTrackCoreHaloRatio', 'RecoTrackConicalness',
                              'RecoShowerPandrizzleDisplacement', 'RecoShowerPandrizzledEdxBestPlane', 'RecoShowerPandrizzleDCA',
                              'RecoShowerPandrizzleWideness', 'RecoShowerPandrizzleEnergyDensity',
                              'RecoShowerPandrizzleEvalRatio', 'RecoShowerPandrizzleConcentration', 'RecoShowerPandrizzleCoreHaloRatio', 'RecoShowerPandrizzleConicalness',
                              'RecoShowerPandrizzleIsFilled',
                              'RecoShowerPandrizzleMinLargestProjectedGapSize', 'RecoShowerPandrizzleMaxInitialGapSize',
                              'RecoShowerPandrizzlePathwayLengthMin', 'RecoShowerPandrizzleMaxShowerStartPathwayScatteringAngle2D',
                              'RecoShowerPandrizzleMaxNPostShowerStartHits', 'RecoShowerPandrizzleMaxPostShowerStartOpeningAngle',
                              'RecoShowerPandrizzleMaxPostShowerStartShowerStartEnergyAsymmetry', 'RecoShowerPandrizzleMinPostShowerStartShowerStartMoliereRadius',
                              'RecoShowerPandrizzleMaxFoundHitRatio',
                              'RecoShowerPandrizzleMaxPostShowerStartScatterAngle', 'RecoShowerPandrizzleMaxPostShowerStartNuVertexEnergyWeightedMeanRadialDistance',
                              'RecoShowerPandrizzleMaxPostShowerStartNuVertexEnergyAsymmetry',
                              'RecoShowerPandrizzleNViewsWithAmbiguousHits', 'RecoShowerPandrizzleAmbiguousHitMaxUnaccountedEnergy',
                              'RecoShowerPandrizzleModularPathwayLength',
                              'RecoShowerPandrizzleModularNuVertexChargeWeightedMeanRadialDistance',
                              'RecoShowerPandrizzleModularMaxNShowerHits'], library='ak')


# In[ ]:


root_dir = os.environ["PLOT_DIR"]

if not os.path.isdir(f'{root_dir}/Plots/') :
    os.makedirs(f'{root_dir}/Plots/')
    
izzle_plot_dir = f'{root_dir}/Plots/IzzleSelection/'
if not os.path.isdir(f'{izzle_plot_dir}') :
    os.makedirs(f'{izzle_plot_dir}')  

pandizzle_vars_plot_dir = f'{root_dir}/Plots/IzzleSelection/PandizzleBDTVars/'
if not os.path.isdir(f'{pandizzle_vars_plot_dir}') :
    os.makedirs(f'{pandizzle_vars_plot_dir}')  

pandrizzle_vars_plot_dir = f'{root_dir}/Plots/IzzleSelection/PandrizzleBDTVars/'
if not os.path.isdir(f'{pandrizzle_vars_plot_dir}') :
    os.makedirs(f'{pandrizzle_vars_plot_dir}')  

enhanced_pandrizzle_vars_plot_dir = f'{root_dir}/Plots/IzzleSelection/EnhancedPandrizzleBDTVars/'
if not os.path.isdir(f'{enhanced_pandrizzle_vars_plot_dir}') :
    os.makedirs(f'{enhanced_pandrizzle_vars_plot_dir}')  

backup_pandrizzle_vars_plot_dir = f'{root_dir}/Plots/IzzleSelection/BackupPandrizzleBDTVars/'
if not os.path.isdir(f'{backup_pandrizzle_vars_plot_dir}') :
    os.makedirs(f'{backup_pandrizzle_vars_plot_dir}')  


# <div class="alert alert-block alert-info" style="font-size: 18px;">
#     Pandizzle Variables - Categories + binning match my thesis
# </div>

# In[ ]:


# Pandizzle
track_length_PV = PlotVar('', 'Tracks', 'Track Length [cm]', [0, 1000], 30)
wobbiliness_PV = PlotVar('', 'Tracks', 'Deviation From Straightness [cm]', [0, 40], 20)
dedx_start_PV = PlotVar('', 'Tracks', 'Initial dE/dx [MeV/cm]', [0, 10], 20)
dedx_end_PV = PlotVar('', 'Tracks', 'End dE/dx [MeV/cm]', [0, 10], 20)
dedx_end_ratio_PV = PlotVar('', 'Tracks', 'End Region dE/dx Ratio', [0, 4], 20)
michel_n_hits_PV =  PlotVar('', 'Tracks', 'Michel - Number of 2D Hits', [-2, 20], 22)
michel_electron_mva_PV =  PlotVar('', 'Tracks', 'Michel - MVA Electron Score', [-2, 1], 12)
michel_energy_PV =  PlotVar('', 'Tracks', 'Michel - Reco Energy [MeV]', [-2, 1], 12)
track_eval_ratio_PV =  PlotVar('', 'Tracks', 'Eigenvalue Ratio', [0.0, 0.1], 20)
track_concentration_PV =  PlotVar('', 'Tracks', 'Concentration [/cm]', [0, 20], 40)
track_core_halo_PV =  PlotVar('', 'Tracks', 'Halo-Core Ratio', [0, 10], 20)
track_conicalness_PV =  PlotVar('', 'Tracks', 'Conicalness [stupid units]', [0, 5], 20)

# Target mask
#target_mask = (nusel_branches['RecoPFPRecoCompleteness'] > 0.5) & (nusel_branches['RecoPFPRecoHitPurity'] > 0.5) & (nusel_branches['RecoPFPTruePrimary'] == 1) & (nusel_branches['RecoPFPIsPrimary'] == 1)
muon_target_mask = (nusel_branches['RecoPFPTruePrimary'] == 1) & (nusel_branches['RecoPFPIsPrimary'] == 1) & (nusel_branches['RecoPFPTrackShowerScore'] > 0.5) 

# Flatten arrays
true_pdg = ak.to_numpy(ak.flatten(nusel_branches['RecoPFPTruePDG'][muon_target_mask]))
track_length = ak.to_numpy(ak.flatten(nusel_branches['RecoTrackLength'][muon_target_mask]))
deviation_from_straightness = ak.to_numpy(ak.flatten(nusel_branches['RecoTrackDeflecAngleSD'][muon_target_mask]))
dedx_start = ak.to_numpy(ak.flatten(nusel_branches['RecoTrackdEdxStart'][muon_target_mask]))
dedx_end = ak.to_numpy(ak.flatten(nusel_branches['RecoTrackdEdxEnd'][muon_target_mask]))
dedx_end_ratio = ak.to_numpy(ak.flatten(nusel_branches['RecoTrackdEdxEndRatio'][muon_target_mask]))
michel_n_hits = ak.to_numpy(ak.flatten(nusel_branches['RecoTrackMichelNHits'][muon_target_mask]))
michel_electron_mva = ak.to_numpy(ak.flatten(nusel_branches['RecoTrackMichelElectronMVA'][muon_target_mask]))
michel_energy = ak.to_numpy(ak.flatten(nusel_branches['RecoTrackMichelRecoEnergyPlane2'][muon_target_mask]))
track_eval_ratio = ak.to_numpy(ak.flatten(nusel_branches['RecoTrackEvalRatio'][muon_target_mask]))
track_concentration = ak.to_numpy(ak.flatten(nusel_branches['RecoTrackConcentration'][muon_target_mask]))
track_core_halo_ratio = ak.to_numpy(ak.flatten(nusel_branches['RecoTrackCoreHaloRatio'][muon_target_mask]))
track_conicalness = ak.to_numpy(ak.flatten(nusel_branches['RecoTrackConicalness'][muon_target_mask]))


# In[ ]:


muon_signal_mask = (np.abs(true_pdg) == 13)


# In[ ]:


# Topology vars
fig, ax = plt.subplots(ncols=2, nrows=1, figsize=(10, 6))
PlotSignalBackgroundVar(track_length, muon_signal_mask, ~muon_signal_mask, track_length_PV, ax[0], x_label=track_length_PV.x_label, title='', show_under_over_flow=True)
PlotSignalBackgroundVar(deviation_from_straightness, muon_signal_mask, ~muon_signal_mask, wobbiliness_PV, ax[1], x_label=wobbiliness_PV.x_label, title='', show_under_over_flow=True)
plt.close(fig)                    
fig.savefig(f'{pandizzle_vars_plot_dir}/TopologyVars.pdf', bbox_inches='tight')


# In[ ]:


# Calorimetric vars
fig, ax = plt.subplots(ncols=3, nrows=1, figsize=(16, 6))
PlotSignalBackgroundVar(dedx_start, muon_signal_mask, ~muon_signal_mask, dedx_start_PV, ax[0], x_label=dedx_start_PV.x_label, title='', show_under_over_flow=True)
PlotSignalBackgroundVar(dedx_end, muon_signal_mask, ~muon_signal_mask, dedx_end_PV, ax[1], x_label=dedx_end_PV.x_label, title='', show_under_over_flow=True)
PlotSignalBackgroundVar(dedx_end_ratio, muon_signal_mask, ~muon_signal_mask, dedx_end_ratio_PV, ax[2], x_label=dedx_end_ratio_PV.x_label, title='', show_under_over_flow=True)
plt.close(fig)                    
fig.savefig(f'{pandizzle_vars_plot_dir}/CalorimetryVars.pdf', bbox_inches='tight')


# In[ ]:


# Michel vars
fig, ax = plt.subplots(ncols=3, nrows=1, figsize=(16, 6))
PlotSignalBackgroundVar(michel_n_hits, muon_signal_mask, ~muon_signal_mask, michel_n_hits_PV, ax[0], x_label=michel_n_hits_PV.x_label, title='', show_under_over_flow=True)
PlotSignalBackgroundVar(michel_electron_mva, muon_signal_mask, ~muon_signal_mask, michel_electron_mva_PV, ax[1], x_label=michel_electron_mva_PV.x_label, title='', show_under_over_flow=True)
PlotSignalBackgroundVar(michel_energy, muon_signal_mask, ~muon_signal_mask, michel_energy_PV, ax[2], x_label=michel_energy_PV.x_label, title='', show_under_over_flow=True)
plt.close(fig)                    
fig.savefig(f'{pandizzle_vars_plot_dir}/MichelVars.pdf', bbox_inches='tight')


# In[ ]:


# Track-shower vars (i.e. the warwick pid)
fig, ax = plt.subplots(ncols=2, nrows=2, figsize=(16, 10))
PlotSignalBackgroundVar(track_concentration, muon_signal_mask, ~muon_signal_mask, track_concentration_PV, ax[0][0], x_label=track_concentration_PV.x_label, title='', show_under_over_flow=True)
PlotSignalBackgroundVar(track_core_halo_ratio, muon_signal_mask, ~muon_signal_mask, track_core_halo_PV, ax[0][1], x_label=track_core_halo_PV.x_label, title='', show_under_over_flow=True)
PlotSignalBackgroundVar(track_conicalness, muon_signal_mask, ~muon_signal_mask, track_conicalness_PV, ax[1][0], x_label=track_conicalness_PV.x_label, title='', show_under_over_flow=True)
PlotSignalBackgroundVar(track_eval_ratio, muon_signal_mask, ~muon_signal_mask, track_eval_ratio_PV, ax[1][1], x_label=track_eval_ratio_PV.x_label, title='', show_under_over_flow=True)
plt.close(fig)                    
fig.savefig(f'{pandizzle_vars_plot_dir}/WarwickPIDVars.pdf', bbox_inches='tight')


# <div class="alert alert-block alert-info" style="font-size: 18px;">
#     Pandrizzle Variables - Categories + binning match my thesis
# </div>

# In[ ]:


displacement_PV = PlotVar('', 'Showers', 'Displacement [cm]', [0, 99], 99)
initial_dedx_PV = PlotVar('', 'Showers', 'Initial dE/dx [MeV/cm]', [-2, 15], 34)
dca_PV = PlotVar('', 'Showers', 'Distance of Closest Approach [cm]', [0, 49], 49)
wideness_PV = PlotVar('', 'Showers', 'Wideness [radians/cm]', [0.0, 0.03], 30)
energy_density_PV = PlotVar('', 'Showers', 'Energy Density [MeV/cm3]', [-1.0, 1.5], 25)
shower_eval_ratio_PV =  PlotVar('', 'Tracks', 'Eigenvalue Ratio', [0.0, 0.8], 20)
shower_concentration_PV =  PlotVar('', 'Tracks', 'Concentration [/cm]', [0, 12], 24)
shower_core_halo_PV =  PlotVar('', 'Tracks', 'Halo-Core Ratio', [0, 10], 20)
shower_conicalness_PV =  PlotVar('', 'Tracks', 'Conicalness [stupid units]', [0, 20], 40)

# Target mask
#target_mask = (nusel_branches['RecoPFPRecoCompleteness'] > 0.5) & (nusel_branches['RecoPFPRecoHitPurity'] > 0.5) & (nusel_branches['RecoPFPTruePrimary'] == 1) & (nusel_branches['RecoPFPIsPrimary'] == 1)
electron_target_mask = (nusel_branches['RecoPFPTruePrimary'] == 1) & (nusel_branches['RecoPFPIsPrimary'] == 1) & (nusel_branches['RecoPFPTrackShowerScore'] < 0.5) 

# Flatten arrays
true_pdg = ak.to_numpy(ak.flatten(nusel_branches['RecoPFPTruePDG'][electron_target_mask]))
displacement = ak.to_numpy(ak.flatten(nusel_branches['RecoShowerPandrizzleDisplacement'][electron_target_mask]))
initial_dedx = ak.to_numpy(ak.flatten(nusel_branches['RecoShowerPandrizzledEdxBestPlane'][electron_target_mask]))
dca = ak.to_numpy(ak.flatten(nusel_branches['RecoShowerPandrizzledEdxBestPlane'][electron_target_mask]))
wideness = ak.to_numpy(ak.flatten(nusel_branches['RecoShowerPandrizzleWideness'][electron_target_mask]))
energy_density = ak.to_numpy(ak.flatten(nusel_branches['RecoShowerPandrizzleEnergyDensity'][electron_target_mask]))
shower_eval_ratio = ak.to_numpy(ak.flatten(nusel_branches['RecoShowerPandrizzleEvalRatio'][electron_target_mask]))
shower_concentration = ak.to_numpy(ak.flatten(nusel_branches['RecoShowerPandrizzleConcentration'][electron_target_mask]))
shower_core_halo_ratio = ak.to_numpy(ak.flatten(nusel_branches['RecoShowerPandrizzleCoreHaloRatio'][electron_target_mask]))
shower_conicalness = ak.to_numpy(ak.flatten(nusel_branches['RecoShowerPandrizzleConicalness'][electron_target_mask]))


# In[ ]:


electron_signal_mask = (np.abs(true_pdg) == 11)


# In[ ]:


# Smoking gun vars
fig, ax = plt.subplots(ncols=3, nrows=1, figsize=(20, 6))
PlotSignalBackgroundVar(displacement, electron_signal_mask, ~electron_signal_mask, displacement_PV, ax[0], x_label=displacement_PV.x_label, title='', show_under_over_flow=True)
PlotSignalBackgroundVar(initial_dedx, electron_signal_mask, ~electron_signal_mask, initial_dedx_PV, ax[1], x_label=initial_dedx_PV.x_label, title='', show_under_over_flow=True)
PlotSignalBackgroundVar(dca, electron_signal_mask, ~electron_signal_mask, dca_PV, ax[2], x_label=dca_PV.x_label, title='', show_under_over_flow=True)

plt.close(fig)                    
fig.savefig(f'{pandrizzle_vars_plot_dir}/SmokingGunVars.pdf', bbox_inches='tight')


# In[ ]:


# Others.. 
fig, ax = plt.subplots(ncols=2, nrows=1, figsize=(20, 6))
PlotSignalBackgroundVar(wideness, electron_signal_mask, ~electron_signal_mask, wideness_PV, ax[0], x_label=wideness_PV.x_label, title='', show_under_over_flow=True)
PlotSignalBackgroundVar(energy_density, electron_signal_mask, ~electron_signal_mask, energy_density_PV, ax[1], x_label=energy_density_PV.x_label, title='', show_under_over_flow=True)

plt.close(fig)                    
fig.savefig(f'{pandrizzle_vars_plot_dir}/NotSmokingGunVars.pdf', bbox_inches='tight')


# In[ ]:


# Track-shower vars (i.e. the warwick pid)
fig, ax = plt.subplots(ncols=2, nrows=2, figsize=(16, 10))
PlotSignalBackgroundVar(shower_concentration, electron_signal_mask, ~electron_signal_mask, shower_concentration_PV, ax[0][0], x_label=shower_concentration_PV.x_label, title='', show_under_over_flow=True)
PlotSignalBackgroundVar(shower_core_halo_ratio, electron_signal_mask, ~electron_signal_mask, shower_core_halo_PV, ax[0][1], x_label=shower_core_halo_PV.x_label, title='', show_under_over_flow=True)
PlotSignalBackgroundVar(shower_conicalness, electron_signal_mask, ~electron_signal_mask, shower_conicalness_PV, ax[1][0], x_label=shower_conicalness_PV.x_label, title='', show_under_over_flow=True)
PlotSignalBackgroundVar(shower_eval_ratio, electron_signal_mask, ~electron_signal_mask, shower_eval_ratio_PV, ax[1][1], x_label=shower_eval_ratio_PV.x_label, title='', show_under_over_flow=True)

plt.close(fig)                    
fig.savefig(f'{pandrizzle_vars_plot_dir}/WarwickPIDVars.pdf', bbox_inches='tight')


# <div class="alert alert-block alert-info" style="font-size: 18px;">
#     Pandrizzle Connection Pathway Variables - Categories + binning match my thesis
# </div>

# In[ ]:


largest_gap_PV = PlotVar('', 'Showers', 'Initial Region Gap Size [cm]', [-1.0, 2.0], 30)
initial_gap_PV = PlotVar('', 'Showers', 'Initial Gap Size [cm]', [-2.0, 4.0], 60)
pathway_length_PV = PlotVar('', 'Showers', 'Pathway Length [cm]', [-2.0, 30.0], 32)
pathway_deviation_PV = PlotVar('', 'Showers', 'Connection Pathway Deviation [cm]', [-2.0, 10.0], 24)
shower_n_hits_PV = PlotVar('', 'Showers', 'Number of Shower Hits', [-2.0, 2000.0], 75)
shower_opening_angle_PV = PlotVar('', 'Showers', 'Opening Angle', [-1.0, 20.0], 42)
shower_energy_asymmetry_PV = PlotVar('', 'Showers', 'Shower Energy Asymmetry', [-0.4, 1.0], 28)
moliere_PV = PlotVar('', 'Showers', 'Moliere Radius', [-2, 10.0], 48)
found_hit_ratio_PV = PlotVar('', 'Showers', 'Found Hit Ratio', [-0.4, 1.5], 19)
scatter_angle_PV = PlotVar('', 'Showers', 'Scatter Angle [degrees]', [-2.0, 30.0], 32)
cp_energy_asymmetry_PV = PlotVar('', 'Showers', 'Connection Pathway Energy Asymmetry', [-0.4, 1.0], 28)
cp_energy_weighted_mean_radial_dist_PV = PlotVar('', 'Showers', 'Connection Pathway Energy Weighted Mean Radial Distance [cm]', [-2.0, 20.0], 44)
n_amb_views_PV = PlotVar('', 'Showers', 'Number of Ambiguous Hit Views', [-2.0, 4.0], 60)
amb_hit_energy_PV = PlotVar('', 'Showers', 'Ambiguous Hit Unaccounted Energy [MeV]', [-10.0, 5.0], 30)


cp_target_mask = (nusel_branches['RecoPFPTruePrimary'] == 1) & (nusel_branches['RecoPFPIsPrimary'] == 1) &\
                 (nusel_branches['RecoPFPTrackShowerScore'] < 0.5) & (nusel_branches['RecoShowerPandrizzlePathwayLengthMin'] > -990)

# Flatten arrays
true_pdg = ak.to_numpy(ak.flatten(nusel_branches['RecoPFPTruePDG'][cp_target_mask]))
largest_gap = ak.to_numpy(ak.flatten(nusel_branches['RecoShowerPandrizzleMinLargestProjectedGapSize'][cp_target_mask]))
initial_gap = ak.to_numpy(ak.flatten(nusel_branches['RecoShowerPandrizzleMaxInitialGapSize'][cp_target_mask]))
pathway_length = ak.to_numpy(ak.flatten(nusel_branches['RecoShowerPandrizzlePathwayLengthMin'][cp_target_mask]))
pathway_deviation = ak.to_numpy(ak.flatten(nusel_branches['RecoShowerPandrizzleMaxShowerStartPathwayScatteringAngle2D'][cp_target_mask]))
shower_n_hits = ak.to_numpy(ak.flatten(nusel_branches['RecoShowerPandrizzleMaxNPostShowerStartHits'][cp_target_mask]))
shower_opening_angle = ak.to_numpy(ak.flatten(nusel_branches['RecoShowerPandrizzleMaxPostShowerStartOpeningAngle'][cp_target_mask]))
shower_energy_asymmetry = ak.to_numpy(ak.flatten(nusel_branches['RecoShowerPandrizzleMaxPostShowerStartShowerStartEnergyAsymmetry'][cp_target_mask]))
moliere = ak.to_numpy(ak.flatten(nusel_branches['RecoShowerPandrizzleMinPostShowerStartShowerStartMoliereRadius'][cp_target_mask]))
found_hit_ratio = ak.to_numpy(ak.flatten(nusel_branches['RecoShowerPandrizzleMaxFoundHitRatio'][cp_target_mask]))
scatter_angle = ak.to_numpy(ak.flatten(nusel_branches['RecoShowerPandrizzleMaxPostShowerStartScatterAngle'][cp_target_mask]))
cp_energy_asymmetry = ak.to_numpy(ak.flatten(nusel_branches['RecoShowerPandrizzleMaxPostShowerStartNuVertexEnergyAsymmetry'][cp_target_mask]))
cp_energy_weighted_mean_radial_dist = ak.to_numpy(ak.flatten(nusel_branches['RecoShowerPandrizzleMaxPostShowerStartNuVertexEnergyWeightedMeanRadialDistance'][cp_target_mask]))
n_amb_views = ak.to_numpy(ak.flatten(nusel_branches['RecoShowerPandrizzleNViewsWithAmbiguousHits'][cp_target_mask]))
amb_hit_energy = ak.to_numpy(ak.flatten(nusel_branches['RecoShowerPandrizzleAmbiguousHitMaxUnaccountedEnergy'][cp_target_mask]))


# In[ ]:


electron_signal_mask = (np.abs(true_pdg) == 11)


# In[ ]:


# Inital region vars
fig, ax = plt.subplots(ncols=2, nrows=1, figsize=(16, 10))
PlotSignalBackgroundVar(largest_gap, electron_signal_mask, ~electron_signal_mask, largest_gap_PV, ax[0], x_label=largest_gap_PV.x_label, title='', show_under_over_flow=True)
PlotSignalBackgroundVar(initial_gap, electron_signal_mask, ~electron_signal_mask, initial_gap_PV, ax[1], x_label=initial_gap_PV.x_label, title='', show_under_over_flow=True)

plt.close(fig)                    
fig.savefig(f'{enhanced_pandrizzle_vars_plot_dir}/InitialRegionVars.pdf', bbox_inches='tight')


# In[ ]:


# Connection pathway vars
fig, ax = plt.subplots(ncols=2, nrows=1, figsize=(16, 10))
PlotSignalBackgroundVar(pathway_length, electron_signal_mask, ~electron_signal_mask, pathway_length_PV, ax[0], x_label=pathway_length_PV.x_label, title='', show_under_over_flow=True)
PlotSignalBackgroundVar(pathway_deviation, electron_signal_mask, ~electron_signal_mask, pathway_deviation_PV, ax[1], x_label=pathway_deviation_PV.x_label, title='', show_under_over_flow=True)

plt.close(fig)                    
fig.savefig(f'{enhanced_pandrizzle_vars_plot_dir}/ConnectionPathwayVars.pdf', bbox_inches='tight')


# In[ ]:


# Shower region variables - does it look like a shower?
fig, ax = plt.subplots(ncols=2, nrows=3, figsize=(16, 10))
PlotSignalBackgroundVar(shower_n_hits, electron_signal_mask, ~electron_signal_mask, shower_n_hits_PV, ax[0][0], x_label=shower_n_hits_PV.x_label, title='', show_under_over_flow=True)
PlotSignalBackgroundVar(shower_opening_angle, electron_signal_mask, ~electron_signal_mask, shower_opening_angle_PV, ax[0][1], x_label=shower_opening_angle_PV.x_label, title='', show_under_over_flow=True)
PlotSignalBackgroundVar(shower_energy_asymmetry, electron_signal_mask, ~electron_signal_mask, shower_energy_asymmetry_PV, ax[1][0], x_label=shower_energy_asymmetry_PV.x_label, title='', show_under_over_flow=True)
PlotSignalBackgroundVar(moliere, electron_signal_mask, ~electron_signal_mask, moliere_PV, ax[1][1], x_label=moliere_PV.x_label, title='', show_under_over_flow=True)
PlotSignalBackgroundVar(found_hit_ratio, electron_signal_mask, ~electron_signal_mask, found_hit_ratio_PV, ax[2][0], x_label=found_hit_ratio_PV.x_label, title='', show_under_over_flow=True)

plt.close(fig)                    
fig.savefig(f'{enhanced_pandrizzle_vars_plot_dir}/ShowerRegionVars.pdf', bbox_inches='tight')


# In[ ]:


# Shower region variables - do the connection pathway and shower region align?
fig, ax = plt.subplots(ncols=3, nrows=1, figsize=(16, 10))
PlotSignalBackgroundVar(scatter_angle, electron_signal_mask, ~electron_signal_mask, scatter_angle_PV, ax[0], x_label=scatter_angle_PV.x_label, title='', show_under_over_flow=True)
PlotSignalBackgroundVar(cp_energy_asymmetry, electron_signal_mask, ~electron_signal_mask, cp_energy_asymmetry_PV, ax[1], x_label=cp_energy_asymmetry_PV.x_label, title='', show_under_over_flow=True)
PlotSignalBackgroundVar(cp_energy_weighted_mean_radial_dist, electron_signal_mask, ~electron_signal_mask, cp_energy_weighted_mean_radial_dist_PV, ax[2], x_label=cp_energy_weighted_mean_radial_dist_PV.x_label, title='', show_under_over_flow=True)

plt.close(fig)                    
fig.savefig(f'{enhanced_pandrizzle_vars_plot_dir}/AlignmentVars.pdf', bbox_inches='tight')


# In[ ]:


# Ambiguous 
fig, ax = plt.subplots(ncols=2, nrows=1, figsize=(16, 10))
PlotSignalBackgroundVar(n_amb_views, electron_signal_mask, ~electron_signal_mask, n_amb_views_PV, ax[0], x_label=n_amb_views_PV.x_label, title='', show_under_over_flow=True)
PlotSignalBackgroundVar(amb_hit_energy, electron_signal_mask, ~electron_signal_mask, amb_hit_energy_PV, ax[1], x_label=amb_hit_energy_PV.x_label, title='', show_under_over_flow=True)

plt.close(fig)                    
fig.savefig(f'{enhanced_pandrizzle_vars_plot_dir}/AmbiguousVars.pdf', bbox_inches='tight')


# <div class="alert alert-block alert-info" style="font-size: 18px;">
#     Backup Pandrizzle Connection Pathway Variables - Categories + binning match my thesis
# </div>

# In[ ]:


modular_pathway_length_PV = PlotVar('', 'Showers', 'Modular - Pathway Length [cm]', [-2.0, 30.0], 32)
modular_cp_energy_weighted_mean_radial_dist_PV = PlotVar('', 'Showers', 'Modular - Connection Pathway Energy Weighted Mean Radial Distance [cm]', [-2.0, 20.0], 44)
modular_shower_n_hits_PV = PlotVar('', 'Showers', 'Modular - Number of Shower Hits', [-2.0, 2000.0], 75)

modular_target_mask = (nusel_branches['RecoPFPTruePrimary'] == 1) & (nusel_branches['RecoPFPIsPrimary'] == 1) &\
                 (nusel_branches['RecoPFPTrackShowerScore'] < 0.5) & (nusel_branches['RecoShowerPandrizzleModularPathwayLength'] > -990)

# Flatten arrays
true_pdg = ak.to_numpy(ak.flatten(nusel_branches['RecoPFPTruePDG'][modular_target_mask]))
modular_pathway_length = ak.to_numpy(ak.flatten(nusel_branches['RecoShowerPandrizzleModularPathwayLength'][modular_target_mask]))
modular_cp_energy_weighted_mean_radial_dist = ak.to_numpy(ak.flatten(nusel_branches['RecoShowerPandrizzleModularNuVertexChargeWeightedMeanRadialDistance'][modular_target_mask]))
modular_shower_n_hits = ak.to_numpy(ak.flatten(nusel_branches['RecoShowerPandrizzleModularMaxNShowerHits'][modular_target_mask]))


# In[ ]:


electron_signal_mask = (np.abs(true_pdg) == 11)


# In[ ]:


fig, ax = plt.subplots(ncols=3, nrows=1, figsize=(16, 10))
PlotSignalBackgroundVar(modular_pathway_length, electron_signal_mask, ~electron_signal_mask, modular_pathway_length_PV, ax[0], x_label=modular_pathway_length_PV.x_label, title='', show_under_over_flow=True)
PlotSignalBackgroundVar(modular_cp_energy_weighted_mean_radial_dist, electron_signal_mask, ~electron_signal_mask, modular_cp_energy_weighted_mean_radial_dist_PV, ax[1], x_label=modular_cp_energy_weighted_mean_radial_dist_PV.x_label, title='', show_under_over_flow=True)
PlotSignalBackgroundVar(modular_shower_n_hits, electron_signal_mask, ~electron_signal_mask, modular_shower_n_hits_PV, ax[2], x_label=modular_shower_n_hits_PV.x_label, title='', show_under_over_flow=True)

plt.close(fig)                    
fig.savefig(f'{backup_pandrizzle_vars_plot_dir}/ModularShowerVars.pdf', bbox_inches='tight')


# In[ ]:




