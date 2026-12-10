# -*- coding: utf-8 -*-
"""
Created on Thu Jul 30 10:14:27 2026

@author: adamalfieri
"""

import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import numpy as np
import warnings
warnings.filterwarnings("ignore")
from matplotlib import rcParams
rcParams.update({'figure.autolayout':True})
from pypalettes import load_cmap
import matplotlib.colors as colors__
from matplotlib.ticker import FormatStrFormatter, AutoMinorLocator,LogLocator,LogFormatterMathtext,ScalarFormatter


# =============================================================================
# User settings
# =============================================================================
FontBig = {'fontsize':18, 'fontweight':'normal', 'family':'Arial'}
FontSmall = {'fontsize':14, 'fontweight':'normal', 'family':'Arial'}
FontMed = {'fontsize':16, 'fontweight':'normal', 'family':'Arial'}
FontLeg   = {'size':16, 'weight':'normal', 'family':'Arial'}
FontLeg2  = {'size':18, 'weight':'normal', 'family':'Arial'}
FontLeg3  = {'size':12, 'weight':'normal', 'family':'Arial'}
FontLeg4  = {'size':14, 'weight':'normal', 'family':'Arial'}

cmap_ = plt.cm.GnBu
colors = cmap_(np.linspace(0.0,0.85,10))
std_colors = [colors[0],colors[4],colors[7]]


default = {
    'palette':  'GnBu',

    }

cmap_ = load_cmap(default['palette'])
colors = cmap_(np.linspace(0.1,1,10))

std_colors = [colors[3],colors[-3],colors[4],colors[-1]]
qual_cols  = []

sc_kwargs = { 's':      100,
             'color':   std_colors[0],
              'ec':     std_colors[-1],
              'zorder': 3,
              }

eb_kwargs = {'color': std_colors[-1],
             'ls':    'none'} #todo

dflt   = {
    'cmap':                     plt.cm.inferno,
    'continuous_map':             ['GnBu', 0.4,1],
    'color spectra':            'vary',
    'color scatter':            std_colors[0],
    'error bar params':         [],
    'dpi':                      500,
    'sz 1x1':                   (5,4),
    'sz 1x2':                   (7,4),
    'sz 1x3':                   (8,3.5),
    'lw' :                      2.0,
    'format':                   True,
    'fit_lw':                   2,
    'fit_zo':                   2
    }

hm_kwargs = {}

lbl_dict = {
    'n':        'n (cm$^{-3}$)',
    'nsq':      'n$^2$ (cm$^{-6}$)',
    'flux':     'φ$_{laser}$ (kW/cm$^2$)',
    'dmu':      '$\Delta\mu$ (eV)',
    'dT':       '$\Delta$T (K)',
    'T':        'T (K)',
    'Ipl':      'I$_{PL}$ (photons/m$^2$/srad/J/s)',
    'E':        'Energy (eV)',
    'PLQY':     'PLQY (%)',
    't_ns':     't (ns)',
    
    }
# =============================================================================
# Formatting
# =============================================================================
def get_lim(x, buffer = 0.08):
    dx = buffer * (x.max() - x.min())
    return x.min() - dx, x.max() + dx

def make_pretty(xx, xlabel = None, ylabel = None,xfrm = '%.1f',yfrm = '%.1f',
                label_dict = FontBig):
    xx.autoscale(False)
    xx.xaxis.set_minor_locator(AutoMinorLocator(2))
    xx.yaxis.set_minor_locator(AutoMinorLocator(2))
    xx.spines['bottom'].set_linewidth(2)
    xx.spines['left'].set_linewidth(2)
    xx.spines['right'].set_linewidth(2)
    xx.spines['top'].set_linewidth(2)
    xx.xaxis.set_tick_params(which='both', width=2)
    xx.yaxis.set_tick_params(which='both', width=2)
    xx.set_xticklabels(xx.get_xticks(), fontdict=FontSmall)
    xx.set_yticklabels(xx.get_yticks(), fontdict=FontSmall)
    if xlabel != None: xx.set_xlabel(xlabel, fontdict = label_dict)
    if ylabel != None: xx.set_ylabel(ylabel, fontdict= label_dict)
    
    if xfrm == 'log':
        xx.xaxis.set_major_formatter(ScalarFormatter(useMathText=True))
        xx.xaxis.get_offset_text().set(**FontSmall)
    else: xx.xaxis.set_major_formatter(FormatStrFormatter(xfrm))
    if yfrm == 'log':
        xx.yaxis.set_major_formatter(ScalarFormatter(useMathText=True))
        xx.yaxis.get_offset_text().set(**FontSmall)
    else: xx.yaxis.set_major_formatter(FormatStrFormatter(yfrm))

def semilogy_pretty(xx,xlabel = '',ylabel = '',xfrm = '%i',label_dict = FontBig): 
    xx.xaxis.set_minor_locator(AutoMinorLocator(2))
    xx.yaxis.set_major_locator(LogLocator())
    xx.spines['bottom'].set_linewidth(2)
    xx.spines['left'].set_linewidth(2)
    xx.spines['right'].set_linewidth(2)
    xx.spines['top'].set_linewidth(2)
    xx.xaxis.set_tick_params(which='both', width=2)
    xx.yaxis.set_tick_params(which='both', width=2)
    xx.set_xlabel(xlabel, fontdict = label_dict)
    xx.set_ylabel(ylabel, fontdict=label_dict)
    xx.set_xticklabels(xx.get_xticks(), fontdict=FontSmall)
    xx.set_yticklabels(xx.get_yticks(), fontdict=FontSmall)
    xx.xaxis.set_major_formatter(FormatStrFormatter(xfrm))
    xx.yaxis.set_major_formatter(LogFormatterMathtext(labelOnlyBase=True))
    
def semilogx_pretty(xx,xlabel = '',ylabel = '',yfrm = '%i',label_dict = FontBig):
    xx.yaxis.set_minor_locator(AutoMinorLocator(2))
    xx.xaxis.set_major_locator(LogLocator())
    xx.spines['bottom'].set_linewidth(2)
    xx.spines['left'].set_linewidth(2)
    xx.spines['right'].set_linewidth(2)
    xx.spines['top'].set_linewidth(2)
    xx.xaxis.set_tick_params(which='both', width=2)
    xx.yaxis.set_tick_params(which='both', width=2)
    xx.set_xlabel(xlabel, fontdict = label_dict)
    xx.set_ylabel(ylabel, fontdict= label_dict)
    xx.set_xticklabels(xx.get_xticks(), fontdict=FontSmall)
    xx.set_yticklabels(xx.get_yticks(), fontdict=FontSmall)
    xx.yaxis.set_major_formatter(FormatStrFormatter(yfrm))
    xx.xaxis.set_major_formatter(LogFormatterMathtext(labelOnlyBase=True))
    
def loglog_pretty(xx,xlabel = '',ylabel = ''):
    xx.xaxis.set_major_locator(LogLocator())
    xx.yaxis.set_major_locator(LogLocator())
    xx.spines['bottom'].set_linewidth(2)
    xx.spines['left'].set_linewidth(2)
    xx.spines['right'].set_linewidth(2)
    xx.spines['top'].set_linewidth(2)
    xx.xaxis.set_tick_params(which='both', width=2)
    xx.yaxis.set_tick_params(which='both', width=2)
    xx.set_xlabel(xlabel, fontdict = FontBig)
    xx.set_ylabel(ylabel, fontdict=FontBig)
    xx.set_xticklabels(xx.get_xticks(), fontdict=FontSmall)
    xx.set_yticklabels(xx.get_yticks(), fontdict=FontSmall)
    xx.xaxis.set_major_formatter(LogFormatterMathtext(labelOnlyBase=True))
    xx.yaxis.set_major_formatter(LogFormatterMathtext(labelOnlyBase=True))
    
def make_secax_pretty(xx,label = '', frm = '%i',xax = True):
    if xax:
        xx.xaxis.set_minor_locator(AutoMinorLocator(2))
        xx.spines['top'].set_linewidth(2)
        xx.xaxis.set_tick_params(which='both', width=2)
        xx.set_xticklabels(xx.get_xticks(), fontdict=FontSmall)
        xx.set_xlabel(label, fontdict = FontBig)
        xx.xaxis.set_major_formatter(FormatStrFormatter(frm))
    else:
        xx.yaxis.set_minor_locator(AutoMinorLocator(2))
        xx.spines['top'].set_linewidth(2)
        xx.yaxis.set_tick_params(which='both', width=2)
        xx.set_yticklabels(xx.get_yticks(), fontdict=FontSmall)
        xx.set_ylabel(label, fontdict = FontBig)
        xx.yaxis.set_major_formatter(FormatStrFormatter(frm))
    
def make_y2_pretty(xx,ylabel = '',yfrm = '%i'):
    xx.yaxis.set_minor_locator(AutoMinorLocator(2))
    xx.set_yticklabels(xx.get_yticks(), fontdict=FontSmall)
    xx.spines['right'].set_linewidth(2)
    xx.yaxis.set_major_formatter(FormatStrFormatter(yfrm))
    xx.set_ylabel(ylabel, fontdict=FontBig)
    
def cbar_pretty(cbar,cfrm = '%.1f',clabel = None):
    cbar.ax.yaxis.set_minor_locator(AutoMinorLocator(2))
    cbar.outline.set_linewidth(2)
    cbar.ax.yaxis.set_tick_params(which='both', width=2, direction='out')
    cbar.ax.set_yticklabels(cbar.ax.get_yticks(), fontdict=FontSmall)
    if cfrm == 'log':
        cbar.ax.yaxis.set_major_formatter(LogFormatterMathtext(labelOnlyBase=True))
    elif cfrm == 'log_linscale':
        cbar.ax.yaxis.set_major_formatter(ScalarFormatter(useMathText=True))
        cbar.ax.yaxis.get_offset_text().set(**FontSmall)
    else:
        cbar.ax.yaxis.set_major_formatter(FormatStrFormatter(cfrm))
    try: #not sure about syntax so doing this
        if isinstance(clabel, str):
            cbar.ax.set_ylabel(clabel, fontdict = FontMed)
    except:
        pass

#%% Section 0. Generic
def _edges(v, log):
    v = np.asarray(v, dtype=float)
    if log:
        v = np.log10(v)
    mid = (v[:-1] + v[1:]) / 2
    e = np.concatenate([[v[0] - (mid[0] - v[0])], mid, [v[-1] + (v[-1] - mid[-1])]])
    return 10**e if log else e

def heatmap(xx, x, y, z, vmin=None, vmax=None, cm='YlGnBu_r', cfrm='%.1f',
            ylabel=None, xlabel=None, add_cbar=True, xfrm='%i', yfrm='%i'):
    z = np.asarray(z)
    vmin = z.min() if vmin is None else vmin
    vmax = z.max() if vmax is None else vmax

    xlog = xfrm == 'log'
    ylog = yfrm == 'log'

    xe, ye = _edges(x, xlog), _edges(y, ylog)
    if xlog: xx.set_xscale('log')
    if ylog: xx.set_yscale('log')

    kw = {'norm' : colors__.LogNorm(vmin = vmin, vmax = vmax)} if cfrm =='log'\
            else dict(vmin=vmin, vmax=vmax)
    ax0 = xx.pcolormesh(xe, ye, z, shading='flat', cmap=plt.get_cmap(cm), **kw)

    if add_cbar:
        cbar = plt.colorbar(ax0, ax=xx)
        cbar_pretty(cbar, cfrm)

    if xlog and ylog:
        loglog_pretty(xx, xlabel=xlabel, ylabel=ylabel)
    elif xlog:
        semilogx_pretty(xx, xlabel=xlabel, ylabel=ylabel, yfrm=yfrm)
    elif ylog:
        semilogy_pretty(xx, xlabel=xlabel, ylabel=ylabel, xfrm=xfrm)
    else:
        make_pretty(xx, ylabel=ylabel, xlabel=xlabel, xfrm=xfrm, yfrm=yfrm)

    xx.set_xlim(xe[0], xe[-1])
    xx.set_ylim(ye[0], ye[-1])
    if not add_cbar: return ax0
    
def compareFits(ax, xs, ys, labels):
    for i, (xi, yi, labeli) in enumerate(zip(xs,ys,labels)):
        ax.plot(xi, yi, label = labeli, color = std_colors[i],
                linewidth = dflt['fit_lw'], zorder = dflt['fit_zo'])
    
    ax.legend(frameon = False, prop = FontLeg)
    
def densityScatterPlot(x, y, ax = None, fig = None, cm = 'YlGnBu_r', sz = 3,
                       add_cbar_to_ax = True, add_cbar_to_fig = False,
                       normalize_c = True, cbar_ax = None,
                       cfrm = 'log_linscale', xyfrm = '%.1f',
                       ylabel = 'Predicted', xlabel = 'Ground Truth'):
    from scipy.stats import gaussian_kde
    assert np.shape(x) == np.shape(y)
    
    if ax == None:
        fig, ax = plt.subplots(1,1,figsize = dflt['sz 1x1'], dpi = dflt['dpi'])
        
    xl_min, xl_max= get_lim(x, buffer = 0.1)
    x_line = np.linspace(xl_min, xl_max, num = 10)
    ax.plot(x_line,x_line, linestyle = 'dashed', color = std_colors[-1])
    
    kernel = gaussian_kde(np.vstack([x, y]))
    c = kernel(np.vstack([x, y]))
    if normalize_c:    
        cnorm = (c - c.min()) / (c.max() - c.min())
        c = cnorm
    ax0 = ax.scatter(x,y, c = c, s = sz, ec = None, zorder = 3, cmap = cm)
    
    if add_cbar_to_ax:
        cbar = plt.colorbar(ax0, ax = ax)
        cbar_pretty(cbar,cfrm)
    
    if add_cbar_to_fig:
        cbar = fig.colorbar(ax0, cax = cbar_ax)
        cbar_pretty(cbar, cfrm, clabel = 'Normalized Density')
        
    make_pretty(ax, xlabel = xlabel, ylabel = ylabel,xfrm = xyfrm, yfrm = xyfrm )
    ax.set_xlim(get_lim(x, buffer = 0.08))
    ax.set_ylim(get_lim(y, buffer = 0.08))

def scatter_(x, y, ax = None, fig = None,scatter_kwargs = {}, label_= None,
             return_ax = False, **frm_kw):
    if ax == None:
        fig, ax = plt.subplots(1,1,figsize = dflt['sz 1x1'], dpi = dflt['dpi'])

    sc_kw = sc_kwargs.copy()
    sc_kw.update(scatter_kwargs)
    ax.scatter(x, y,label = label_, **sc_kw)
    
    make_pretty(ax, **frm_kw)
    ax.set_xlim(get_lim(x, buffer = 0.08))
    ax.set_ylim(get_lim(y, buffer = 0.08))
    if return_ax: return fig, ax
    
#%% Section 1. Hyperspectral PL Measurements and Results
def plot_integrated_xy(E_sorted, cube, objective, ax = None, fig = None, return_ax = False):
    data = cube.data
    
    nx,ny, _ = np.shape(data)
    L = 6.5/objective
    I = np.pi * 1e-4 * np.trapezoid( np.clip(cube.data,0,None), x = E_sorted, axis = 2)
    x = L * ( np.arange(nx, dtype = float) - float(nx)/2 )
    y = L * ( np.arange(ny, dtype = float) - float(ny)/2 )
    if ax == None:
        fig, ax = plt.subplots(1,1,figsize = dflt['sz 1x1'], dpi = dflt['dpi'])
    heatmap(ax, x, y, I, xlabel = 'x ($\mu$m)',ylabel = 'x ($\mu$m)', 
            cm = 'YlGnBu_r',cfrm = 'log_linscale')

#-------------------------------Spectra----------------------------------------
def plotSpectra(E, Ipls, results = {}, normalize = False, ax = None, fig = None, 
                Ifit = None, Efit = None,  Emax = 5.0, 
                return_ax = False, label = '', **plt_kwargs):
    
    if 'Ipl' in results and 'E' in results:
        E    = results['E'].to_numpy().flatten()
        Ipls = results['Ipl'].to_numpy()
    
    idx_plt = E <= Emax
    E = E[idx_plt]
    Ipls = Ipls[idx_plt,:]
    kwargs = dflt
    if ax == None:
        fig, ax = plt.subplots(1,1,figsize = kwargs['sz 1x1'], dpi = kwargs['dpi'])
        
    N    = len(Ipls[0,:])
    map_params = kwargs['continuous_map']
    clrs = load_cmap(map_params[0])(np.linspace(*map_params[1:],N))
    
    y = None
    plotFit = isinstance(Ifit, np.ndarray) and isinstance(Efit, np.ndarray)

    for i in range(N):
        if normalize: y = Ipls[:,i]/Ipls[:,i].max()
        else:         y = Ipls[:,i]
        ax.plot(E,y,color = clrs[i],linewidth = dflt['lw'],zorder = 2)
        
        if plotFit:
            yfit = Ifit[:,i].copy()
            if normalize: yfit /= yfit.max()
            ax.plot(Efit,yfit,color = 'k',linestyle = 'dashed',zorder = 3)
        
    y0_lbl = Ipls.max()
    if normalize: y0_lbl = 1
    if kwargs['format']:
        ylabel = 'I$_{PL}$'
        ax.set_yscale('log')
        if normalize: ylabel += ' (normalized)'
        else:         ylabel += ' (photons/m$^2$/srad/J/s)'
        semilogy_pretty(ax,xlabel = 'Energy (eV)',ylabel = ylabel,xfrm = '%.2f')
        ax.set_xlim(E.min(),E.max())
        ax.text(E.max()-0.025*(E.max()-E.min()),y0_lbl,label,fontdict = FontBig,
                ha = 'right',va = 'top')
        try: fig.tight_layout()
        except AttributeError: pass
    if return_ax: return fig,ax

#-------------------------------Results----------------------------------------
def plotPLQY(results, xaxis = 'n', rec_fit = {}, x_scale = 1e16,
             ax = None, fig = None, label = None, format_ = True, fit_x = [],
             fit_y = [], return_ax = False,
             **plt_kwargs):
    
    
    fits  = results['fits']
    laser = results['laser']
    err   = results['err']
    plqy    = fits['PLQY']
    plqy_err = err['PLQY_err']
    
    x_dict = {
        'power density': {
            'lbl'    : '$\phi_{las}$ (W/cm$^2$)','log'    : True,
            'x': laser['flux'], 'x_err': err['n_err']},
        
        'n':        {'lbl'  : 'n (10$^{16}$ cm$^{-3}$)', 'log': False,  'frm' : '%.1f',
                     'x': fits['n']/x_scale, 'x_err': err['n_err']/x_scale},
        
        'power':    {},
        'G': {},
        }
    
    x     = x_dict[xaxis]['x']
    x_err = x_dict[xaxis]['x_err']
    
    if ax == None:
        fig, ax = plt.subplots(1,1,figsize = dflt['sz 1x1'], dpi = dflt['dpi'])
    plqy_ = plqy * 100
    ax.scatter( x, plqy_, label = label, **sc_kwargs)
    ax.errorbar(x, plqy_, xerr = x_err, yerr = plqy_err*100, **eb_kwargs)
    
    if len(fit_x) > 0 and len(fit_y) > 0:
        ax.plot(fit_x, fit_y, zorder = 2, color = std_colors[-1])
    
    plqy_max = plqy_.max()
    
    if plqy_max >= 1:
        yfrm = '%.1f'
    elif plqy_max >= 0.1:
        yfrm = '%.2f'
    else:
        yfrm = '%.3f'
    
    if format_:
        xlbl = x_dict[xaxis]['lbl']
        ylbl = 'PLQY (%)'
        if x_dict[xaxis]['log']: 
            ax.set_xscale('log')
            semilogx_pretty(ax,xlabel = xlbl,ylabel = ylbl,yfrm = yfrm)
        else:
            make_pretty(ax,xlabel = xlbl,ylabel = ylbl, xfrm = x_dict[xaxis]['frm'],
                            yfrm = yfrm)
            
        dx = x.max() - x.min()
        dy = plqy_.max() - plqy_.min()
        

        ax.set_xlim( x.min() - 0.1 * dx, x.max() + 0.1 * dx)
        ax.set_ylim( plqy_.min() - 0.1 * dy,plqy_.max()+ 0.1 * dy)
        try:
            fig.tight_layout()
        except AttributeError: pass
    
    if return_ax: return fig,ax
        
def plotIpl_n2(results, ax = [], label = None, rec_fit = {},th = 1, **plt_kwargs):
    fits = results['fits']
    err  = results['err']
    I_rate  = results['I_rate'].to_numpy() / 1e26 / (th * 1e-7)
    
    f = None
    kwargs = dflt.update(plt_kwargs)
    if ax == None:
        f,ax = plt.subplots(1,1,figsize = kwargs['sz 1x1'], dpi = kwargs['dpi'])
    else:
        del f
        
    nsq = fits['n']**2  / 1e33
    ax.scatter( nsq, I_rate, label = label, **sc_kwargs)
    ax.errorbar(nsq, I_rate, xerr = (2 * fits['n'] * err['n_err'])/1e33, yerr = None, **eb_kwargs)
    
    if len(rec_fit) != 0:
        ax.plot( nsq, nsq * rec_fit['k2r'], color = 'k', linestyle = 'dashed',
                zorder = 1)
    
    make_pretty(ax,xlabel = 'n$^2$ (10$^{33}$ cm$^{-6}$)',ylabel = 'I$_{PL}$ Rate (10$^{22}$/cm$^{2}$/s)', 
                    xfrm = '%.1f',yfrm = '%.1f')


    dx = nsq.max() - nsq.min()
    dy = I_rate.max() - I_rate.min()
    
    ax.set_xlim(nsq.min() -0.1 * dx, nsq.max()+0.1 * dx)
    ax.set_ylim(I_rate.min() - 0.1*dy, I_rate.max()+0.1*dy)
    
def plotTMu(results, xaxis = 'power density', add_Tlattice = False,
            ax = [], color = [], ec = None, fig = None, **plt_kwargs):
    if len(color) != 0:
        sc_kwargs['color'] = color
    
    fits  = results['fits']
    err   = results['err']
    n       = fits['n']
    n_err   = err['n_err']
    
    dmu     = fits['dmu']
    dmu_err = err['dmu_err']
    T       = fits['T']
    T_err = err['T_err']
    laser = results['laser']
    flux    = laser['flux']
    flux_err= laser['flux uncertainty']
    
    if len(ax) != 3:
        fig, ax = plt.subplots(1,3, figsize = dflt['sz 1x3'])

    nscale = 1e16
    
    yl = ['T (K)', 'Δμ (eV)', 'n (in 10$^{17}$ cm$^{-3}$)']
    ys = [T, dmu, n/nscale]
    es = [T_err, dmu_err, n_err/nscale]
    yfrms = ['%i','%.2f','%.1f']
    ylims = [[280,380],[1.17,1.4],[0,7]]
    xlbl = None
    x    = None
    xerr = None
    
    if xaxis == 'power density':
        if flux.max() > 1000: 
            xlbl, x, xerr = 'φ$_{laser}$ (kW/cm$^2$)', flux/1000, flux_err/1000
        else:
            xlbl, x, xerr = 'φ$_{laser}$ (W/cm$^2$)', flux, flux_err
            
    
    ΔX = x.max()-x.min()
    print(ΔX)

    xlim = get_lim(x,0.1)

    for i, (xx,yi,ee,yli,yfi,ylm) in enumerate(zip(ax,ys,es,yl,yfrms,ylims)):
        
        if add_Tlattice and i == 0:
            Tlat, Tlat_err = fits['Tlat'],err['Tlat_err']
            xx.scatter(x,Tlat, color = std_colors[0],label = 'T$_{lat}$' )
            
            lbl = 'T$_{eff}$'
        else:
            lbl = None
        xx.scatter(  x, yi, label = lbl,**sc_kwargs)
        xx.errorbar( x, yi, xerr = xerr, yerr = ee, **eb_kwargs)        
        make_pretty(xx,xlabel = xlbl,ylabel = yli,xfrm = '%i',yfrm = yfi)
        xx.set_xlim(xlim)
        xx.set_ylim(*ylm)
        
        if i == 0 and add_Tlattice:
            xx.legend(frameon=False,prop = FontLeg3)
            
def plotTmu_ytwin(results, xaxis = 'power density', add_Tlattice = False,
            xb = None, color = [], ec = None, fig = None, **plt_kwargs):
    if len(color) != 0:
        sc_kwargs['color'] = color
    
    fits  = results['fits']
    err   = results['err']
    
    dmu     = fits['dmu']
    dmu_err = err['dmu_err']
    T       = fits['T']
    T_err = err['T_err']
    laser = results['laser']
    flux    = laser['flux']
    flux_err= laser['flux uncertainty']
    Tlat    = fits['Tlat']
    Tlat_err = err['Tlat_err']
    
    if xb == None:
        fig, xb = plt.subplots(1,1, figsize = dflt['sz 1x1'])
    
    xa = xb.twinx()
    
    xlbl = None
    x    = None
    xerr = None
    
    if xaxis == 'power density':
        if flux.max() > 1000: 
            xlbl, x, xerr = 'φ$_{laser}$ (kW/cm$^2$)', flux/1000, flux_err/1000
        else:
            xlbl, x, xerr = 'φ$_{laser}$ (W/cm$^2$)', flux, flux_err
    sc_kwargs['color'] = std_colors[0]    
    xa.scatter(  x, T, **sc_kwargs)
    xa.errorbar( x, T, xerr = xerr, yerr = T_err, **eb_kwargs)        

    make_pretty(xa,xlabel = xlbl,ylabel = 'T (K)',xfrm = '%i',yfrm = '%i')
    
    sc_kwargs['color'] = std_colors[1]
    xb.scatter(  x, dmu, **sc_kwargs)
    xb.errorbar( x, dmu, xerr = xerr, yerr = dmu_err, **eb_kwargs)        
    make_pretty(xb ,xlabel = xlbl,ylabel = '$\Delta\mu$ (eV)',xfrm = '%i',
                    yfrm = '%.2f')
    sc_kwargs['color'] = std_colors[0]
    xa.set_xlim(get_lim(x,0.1))
    xa.set_ylim(get_lim(T))
    xb.set_ylim(get_lim(dmu))
    
def plot_radial_T_mu(T, dmu, r, label = ''):
    
    nR, N = np.shape(T)
    map_params = dflt['continuous_map']
    clrs = load_cmap(map_params[0])(np.linspace(*map_params[1:],N))
    fig, ax = plt.subplots(2, 1, sharex = True, dpi = 500, figsize = (6,6))
    [xa, xb] = ax
    for i in range(N):
        xa.plot(r, T[:,i], color = clrs[i])
        xb.plot(r, dmu[:,i], color = clrs[i])
    
    
    make_pretty(xa,xlabel = None,ylabel = 'T (K)',yfrm = '%i')
    make_pretty(xb,xlabel = 'Radius (pixels)',ylabel = '$\Delta\mu$ (eV)',
                    xfrm = '%i',yfrm = '%.2f')
    if label != '':
        xa.text(r.max()- 5, T.max(),label, ha = 'right', va = 'top', 
                fontdict = FontBig)

    xa.set_ylim(get_lim(T))
    xa.set_xlim(r.min(), r.max())
    xb.set_xlim(r.min(), r.max())
    xb.set_ylim(get_lim(dmu))
    
    fig.tight_layout()
    
def plot_inhRec(results, ax = None, fig = None, return_ax = False):
    
    if ax == None:
        fig, ax = plt.subplots(1,1,figsize = dflt['sz 1x1'], dpi = dflt['dpi'])
    y   = results[ 'integrals'] @ results['kmat']
    Ipl = results['Ipl']
    G   = results['G']
    
    ax.scatter(Ipl,y,label = 'model',marker = 'd', s = 100, ec = std_colors[-1],
               color = std_colors[0])
    ax.scatter(Ipl,results['G'],label = 'measured',ec = std_colors[-1],
               color = std_colors[1])
    
    make_pretty(ax,xlabel = 'Integrated k$_{2,rad}$n$^2$ (1/s)', 
                    ylabel = 'Integrated Generation (1/s)',
                    xfrm = 'log',  yfrm = 'log')
    ax.legend(loc = 'upper left', prop = FontLeg)
    
    dx = Ipl.max()-Ipl.min()
    ax.set_xlim((Ipl.min()-0.05*dx), (Ipl.max()+0.05*dx))
    dy = max(y.max(), G.max()) - min(y.min(),G.min())
    
    ax.set_ylim(min(y.min(),G.min())-0.05*dy, max(y.max(),G.max())+0.05*dy)
    return

def plot_radial_profile(r, y, ylabel = 'I$_{PL}^v$(r) (cm$^{-3}$s$^{-1}$)', yfrm = 'log', semilog = True):
    fig, ax = plt.subplots(1,1,figsize = dflt['sz 1x1'],dpi = dflt['dpi'])
    
    xlabel = 'Radius ($\mu$m)'
    xfrm = '%i'
    params = [ax, xlabel, ylabel,xfrm,yfrm ]
    if np.ndim(y) == 1:
        if semilog:
            ax.semilogy( r, y, linewidth = 2, color = std_colors[-1])
        else:
            ax.plot( r, y, linewidth = 2, color = std_colors[-1])
            
    else:
        N = len(y[0,:])
        map_params = dflt['continuous_map']
        clrs = load_cmap(map_params[0])(np.linspace(*map_params[1:],N))
        
        for i in range(N):
            if semilog:
                ax.semilogy( r, y[:,i], linewidth = 2, color = clrs[i])
                
            else:
                ax.plot( r, y[:,i], linewidth = 2, color = clrs[i])
                
                
    if semilog: semilogy_pretty(*params[:-1])
    else:       make_pretty(*params)
    ax.set_ylim( y.min(), y.max())
    ax.set_xlim( r.min(), r.max())
    fig.tight_layout()


def plotQ(results, ax = None, fig = None, **plt_kwargs):
    fits  = results['fits']
    err   = results['err']
    T     = fits['T']
    T_err = err['T_err']
    Pth     = fits['Pth']
    Pth_err = err['Pth_err']
    Q       = results['Q'].to_numpy()
    
    if 'Tlat' in fits.keys():
        Tlat  = fits['Tlat']
    else: Tlat = 293
    if ax == None:
        fig, ax  = plt.subplots(1,1,figsize = dflt['sz 1x1'],dpi = dflt['dpi'])
    deltaT = T-Tlat
    ax.scatter(deltaT, Pth,**sc_kwargs)
    ax.errorbar(deltaT, Pth, xerr = T_err, yerr = Pth_err,**eb_kwargs)
    
    make_pretty(ax,xlabel = '$\Delta$T (K)',ylabel = 'P$_{th}$ (W/cm$^2$)',
                    xfrm = '%i',yfrm = '%i')
    try: fig.tight_layout()
    except AttributeError: pass

    ax.set_xlim( get_lim(deltaT) )
    ax.set_ylim( get_lim(Pth) )
    
    ax.plot(deltaT, Q[0]*deltaT,linestyle = 'dashed',color = 'k')
    
    
    ax.text(-0.04 * Pth.max()-Pth.min(),Pth.max() + 0.5 * 0.08,'Q = %.1f ± %.2f W/K/cm$^2$'%(Q[0],Q[-1]),ha = 'left',
            va = 'top',fontdict = FontBig)
    
def plotQ_no_pd(deltaT, Pth, Pth_err, Q, results = None, ax = None, fig = None, **plt_kwargs):
    if ax == None:
        fig, ax  = plt.subplots(1,1,figsize = dflt['sz 1x1'],dpi = dflt['dpi'])
    ax.scatter(deltaT, Pth,**sc_kwargs)
    ax.errorbar(deltaT, Pth, xerr = None, yerr = Pth_err,**eb_kwargs)
    ax.plot(deltaT, Q*deltaT,linestyle = 'dashed',color = 'k')
    make_pretty(ax,xlabel = '$\Delta$T (K)',ylabel = 'P$_{th}$ (W/cm$^2$)',
                    xfrm = '%i',yfrm = '%i')
    ax.set_xlim( get_lim(deltaT) )
    ax.set_ylim( get_lim(Pth) )
#TODO Visualizing radial averages and fits as function of radial position
#---------------------------------Images---------------------------------------
def laserSpot(im,x,y, p0 = []):
    
    def format_xx(xx,xlim = [x.min(),x.max()], ylim = [y.min(),y.max()],
                  text_ = 'Laser Spot', ylbl = 'y ($\mu$m)'):
        make_pretty(xx,xlabel = 'x ($\mu$m)',ylabel = ylbl,
                        xfrm = '%i',yfrm = '%i')
        xx.set_xlim(*xlim)
        xx.set_ylim(*ylim)
        Dx = xlim[1]-xlim[0]
        Dy = ylim[1]-ylim[0]
        
        xx.text(xlim[0] + 0.025 * Dx, ylim[1]-0.025*Dy,text_,color = 'w',
                fontdict = FontBig, va = 'top')
    
    addGauss = len(p0) == 4
    ncols    = 1 + int(addGauss)
    
    fs = None
    if addGauss: fs = dflt['sz 1x2']
    else: fs = dflt['1x1'] 
    
    fig,ax = plt.subplots(1,ncols,sharex = True, sharey = True,figsize = fs)
    ax.pcolor(x,y,im, vmin = 0, vmax = 1,cmap = plt.get_cmap(cmap_))
    format_xx(ax)

    fig.tight_layout()
    
def plotPLImage(): #todo
    return
#todo Fit maps

#%% Section 2. TRPL measurements and fits
def plot_TRPL_power_series(results,normalize = False, rec_fit = {} , 
                           ax = None, fig = None, fits = [],return_ax = False, 
                           label = '', **plt_kwargs):
    f = None
    kwargs = dflt
    if ax == None:
        f,ax = plt.subplots(1,1,figsize = kwargs['sz 1x1'], dpi = kwargs['dpi'])
    else:
        del f

    N    = len(results)
    map_params = kwargs['continuous_map']
    clrs = load_cmap(map_params[0])(np.linspace(*map_params[1:],N))
    
    y = None

    for i, d in enumerate( results.values() ):
        ax.plot(d['t'],d['trpl'],color = clrs[i],linewidth = dflt['lw'])
        
    if kwargs['format']:
        ax.set_yscale('log')
        ylabel = 'PL'
        semilogy_pretty(ax,xlabel = 't (ns)',ylabel = ylabel,xfrm = '%i')
        ax.set_xlim(-10,500)
        ax.set_ylim(1e-6,10)
        try: fig.tight_layout()
        except AttributeError: pass
    if return_ax: return fig,ax
    
    return

def T_dmu_no_pd(dmu, dmu_err, T, T_err, flux, flux_err, plr_res, xb = None):

    if xb == None:
        fig, ax = plt.subplots(2,1, figsize = (4,7), sharex = True)
    
    [xa, xb] = ax
    
    xlbl = None
    x    = None
    xerr = None
    if flux.max() > 1000: 
        xlbl, x, xerr = 'φ$_{laser}$ (kW/cm$^2$)', flux/1000, flux_err/1000
    else:
        xlbl, x, xerr = 'φ$_{laser}$ (W/cm$^2$)', flux, flux_err
        
    sc_kwargs['color'] = std_colors[1]    
    xa.scatter(  x, T, label = 'MLP Fit', **sc_kwargs)
    xa.errorbar( x, T, xerr = xerr, yerr = T_err, **eb_kwargs)    
    
    
    sc_kwargs['color'] = std_colors[1]
    xb.scatter(  x, dmu, **sc_kwargs)
    xb.errorbar( x, dmu, xerr = xerr, yerr = dmu_err, **eb_kwargs)      
    
    sc_kwargs['color'] = 'w'
    sc_kwargs['ec']    = std_colors[1]
    sc_kwargs['lw']    = 2
    sc_kwargs['marker'] = 'v'
    xa.scatter( x, plr_res['fits']['T'], label = 'PLR Fit',**sc_kwargs)
    
    
    xb.scatter( x, plr_res['fits']['dmu'], **sc_kwargs)
    xa.legend(prop = FontLeg)
    make_pretty(xa,xlabel = None,ylabel = 'T (K)',xfrm = '%i',yfrm = '%i')
    
    make_pretty(xb ,xlabel = xlbl,ylabel = '$\Delta\mu$ (eV)',xfrm = '%i',
                    yfrm = '%.2f')
    sc_kwargs['color'] = std_colors[0]
    xa.set_xlim(get_lim(x,0.1))
    xb.set_xlim(get_lim(x,0.1))
    xa.set_ylim(get_lim(plr_res['fits']['T']))
    xb.set_ylim(get_lim(dmu))
#%% Section 3. Dante Hot Carrier Solver Outputs
def plot_JV(V,J,ax = None,format_ = True,color = colors[2], label = None,
            return_ax = False,add_legend = False):
    
    f = None
    if ax == None:
        f,ax = plt.subplots(1,1,dpi = 400,figsize = (5,5))
    else:
        del f
        
    ax.plot(V,J, color = color,label = label)
    
    if format_:
        make_pretty(ax,'Voltage (V)', 'J (mA/cm$^{2}$)','%.1f','%i')
        ax.set_ylim(0,1.1*J.max())
        ax.set_xlim(0,1.1*V.max())
    if add_legend:
        ax.legend(frameon = False,prop = FontLeg,bbox_to_anchor = (1,1),
                  loc = 'upper left')
        
    if return_ax: return f, ax
        
def plot_TH_mu_J_eta(results,p_in,f = None,ax = None,format_ = True, return_ax = False, 
                     analytical_sol = False, color = colors[7],ls = 'solid'):
    
    if not hasattr(ax,"__iter__"):
        f,ax = plt.subplots(2,2,sharex=True, dpi = 500, figsize = (6,6))
    
    xa = ax[0,0]
    xb = ax[1,0]
    xc = ax[0,1]
    xd = ax[1,1]
    
    V,J = results[:,0], results[:,3]
    pce = V*J/p_in * 1000 #1000x term converts J into W/m^2 and pce into percent
    
    yvals = [results[:,1],results[:,2],J,pce]
    xlist = [xa,xb,xc,xd]
    xlbls = [None,'Voltage (V)',None,'Voltage (V)']
    ylbls = ['T$_{carrier}$ (K)','$\Delta\mu$ (eV)','J (mA/cm$^2$)','PCE (%)']
    yfrms = ['%i','%.2f','%i','%i']
    
    for xx,yv,xl,yl,yf in zip(xlist,yvals,xlbls,ylbls,yfrms):
        xx.plot(V,yv,color = color,linestyle = ls)
        make_pretty(xx,xlabel = xl,ylabel = yl,yfrm = yf)
        xx.set_xlim(0,1.1*V.max())
        
        if xx in [xa,xb]: 
            pad = 0.05 * max(np.abs(yv.min()),np.abs(yv.max()))
            xx.set_ylim(yv.min() - pad, yv.max() + pad)
        else:
            xx.set_ylim(0, 1.1*yv.max())

    f.tight_layout()
    
    if return_ax: return f, ax
    
def plot_sim_heatmap(x,y,z,x_ax = 'd',y_ax = 'F',z_ax = 'PCE',ax = None,f = None,
                     cbar = True):
    
    if ax == None:
        f,ax = plt.subplots(1,1,dpi = 400,figsize = (5,5))
        
    dict_ax = {
        'd': {'xlabel': 'Thickness (nm)','xfrm': '%i'},
        'F': {'xlabel': 'Thickness (nm)','xfrm': '%i'},
        'FC': {'xlabel': 'Thickness (nm)','xfrm': '%i'},
        'qvFC': {'ylabel': 'Thickness (nm)','yfrm': '%i'},
        
        'PCE': {'cfrm': '%i', 'label' : 'PCE (%)'},
        'Voc': {'cfrm': '%.2f', 'label' : 'V$_{oc}$ (V)'},
        
        }
    
    heatmap(ax,x,y,z,)
    
    
    return

#%% Section 4. Visualize Optical Calculations
def plot_nk( x, n, k, energy_ = True, ax = None, fig = None, twin = True,
             ls = '-', ylbl1 = 'n', ylbl2  = 'k',yfrm = '%.1f', return_ax = False):
    assert np.shape(n) == np.shape(k)
    assert np.ndim(x)  == 1
    
    if ax == None:
        fig,ax = plt.subplots(1,1,dpi = 400,figsize = (5,5))
    xk = ax.twinx() if twin else ax
    
    if np.ndim(n) == 1:
        ax.plot(x,n,color = std_colors[2],linewidth = 2, linestyle = ls)
        xk.plot(x,k,color = std_colors[-1], linewidth = 2, linestyle = ls)
    elif np.ndim(n) == 2:
        _, N = np.shape(n)
        map_params = dflt['continuous_map']
        clrs = load_cmap(map_params[0])(np.linspace(*map_params[1:],N))    
        
        for i, clr in enumerate(clrs):
            ax.plot(x, n[:,i], color = clr, linewidth = 2, linestyle = '-')
            xk.plot(x, k[:,i], color = clr, linewidth = 2, linestyle = '--')
            
    xlbl = 'Energy (eV)' if energy_ else '%i'
    xfrm = '%.2f' if energy_ else '%i'
        
    make_pretty(ax, xlabel = xlbl, ylabel = ylbl1, xfrm = xfrm, yfrm = yfrm)
    if twin:
        make_y2_pretty(xk, ylabel = ylbl2, yfrm = yfrm)
    ax.set_xlim( x.min(), x.max() )
    
    if twin: 
        ax.set_ylim( get_lim(n) )
        xk.set_ylim( get_lim(k) )
    
    else:
        ax.set_ylim( 0.0, n.max() * 1.08)
    fig.tight_layout()
    
    if return_ax:
        return fig, ax

def plot_nkfit(x, n, k, nfit, kfit, energy_ = True, ax = None, fig = None,
              ylbl1 = 'n , k', yfrm = '%.1f', return_ax = False):
    
    assert np.shape(n) == np.shape(k)
    assert np.ndim(x)  == 1
    
    real_clr = std_colors[2]
    fit_clr  = std_colors[-1]
    
    if ax == None:
        fig,ax = plt.subplots(2,1,dpi = 400,figsize = (4,7), sharex = True)
    [xa,xb] = ax
    if np.ndim(n) == 1:
        xa.plot(x,n,color = real_clr ,linewidth = 2)
        xb.plot(x,k,color = real_clr , linewidth = 2)
        xa.plot(x,nfit,color = fit_clr ,linewidth = 2, linestyle = '--')
        xb.plot(x,kfit,color = fit_clr , linewidth = 2, linestyle = '--')
    elif np.ndim(n) == 2:
        _, N = np.shape(n)
        
        for i in range(N):
            xa.plot(x, n[:,i], color = real_clr, linewidth = 2, linestyle = '-')
            xb.plot(x, k[:,i], color = real_clr, linewidth = 2, linestyle = '-')
            xa.plot(x, nfit[:,i], color = fit_clr, linewidth = 2, linestyle = '--')
            xb.plot(x, kfit[:,i], color = fit_clr, linewidth = 2, linestyle = '--')
            
    xlbl = 'Energy (eV)' if energy_ else '%i'
    xfrm = '%.2f' if energy_ else '%i'
        
    make_pretty(xa, xlabel = None, ylabel = 'n', xfrm = xfrm, yfrm = yfrm)
    make_pretty(xb, xlabel = xlbl, ylabel = 'k', xfrm = xfrm, yfrm = yfrm)
    xa.set_xlim( x.min(), x.max() )
    xb.set_xlim( x.min(), x.max() )
    xa.set_ylim( get_lim(n) )
    xb.set_ylim( get_lim(k) )
    fig.tight_layout()
    
    if return_ax:
        return fig, ax
    
    return

def plotAbsorbance(x,A,ax = None, fig = None,x_axis = 'E',wl_las = 532,plot_laser = False,
                   log = False):
    
    if ax == None:
        fig,ax = plt.subplots(1,1,dpi = 400,figsize = (5,5))
        
    N    = len(A[0,:])
    map_params = dflt['continuous_map']
    cols = load_cmap(map_params[0])(np.linspace(*map_params[1:],N)) if N >= 1\
        else [std_colors[2]]
    ax.set_prop_cycle(color=cols)
    
    if log:
        ax.semilogy(x, A,linewidth = 2)
    else:
        ax.plot(x,A,linewidth = 2)
    
    
    mk_pretty_dict = {'ylabel': 'Absorbance'}
    if not log: mk_pretty_dict['yfrm'] = '%.1f'
    if x_axis == 'E':
        if plot_laser: ax.axvline(1239.84/wl_las,color= 'k',linestyle = 'dashed')
        mk_pretty_dict['xlabel'] = 'Energy (eV)'
        mk_pretty_dict['xfrm']   = '%.2f'
    else:
        if plot_laser: ax.axvline(wl_las,color= 'k',linestyle = 'dashed')
        mk_pretty_dict['xlabel'] = 'Wavelength (nm)'
        mk_pretty_dict['xfrm']   = '%i'
    if log:
        semilogy_pretty(ax,**mk_pretty_dict)
    else:
        make_pretty(ax,**mk_pretty_dict) 
        ax.set_ylim(0,1)
    ax.set_xlim(x.min(),x.max())
    

def plotLayerResA(x,A_layer,A_tot = [],labels = [],ax = None, fig = None, 
                  x_axis = 'E', wl_las = 532):
    
    if ax == None:
        fig,ax = plt.subplots(1,1,dpi = 400,figsize = (5,5))
    if len(A_tot) == 0:
        A_tot = np.sum(A_layer,axis = 1)
    ax.plot(x,A_tot,color = std_colors[0],label = 'Total')

    mk_pretty_dict = {'ylabel': 'Absorbance',
                      'yfrm':   '%.1f'}

    if np.ndim(A_layer) == 1:
        ax.plot(x,A_layer,color = std_colors[2],label = 'Active')
    else:
        N = len(A_layer[0,:])
        colors = dflt['cmap'](np.linspace(0.2,0.85,N))
        
        if len(labels) != N: labels = ['Layer %i'%(i+1) for i in range(N)]
        
        for i in range(N):
            ax.plot(x,A_layer[:,i],label = labels[i],color = colors[i])
            
    if x_axis == 'E':
        ax.axvline(1239.8/wl_las,color= 'k',linestyle = 'dashed')
        mk_pretty_dict['xlabel'] = 'Energy (eV)'
        mk_pretty_dict['xfrm']   = '%.2f'
    else:
        ax.axvline(wl_las,color= 'k',linestyle = 'dashed')
        mk_pretty_dict['xlabel'] = 'Wavelength (nm)'
        mk_pretty_dict['xfrm']   = '%i'
    ax.legend(frameon = False,prop = FontLeg)
    make_pretty(ax,**mk_pretty_dict)

def plotPabs():
    return

#%% Section 5. Inhomogeneous averaging characterization
def plot_x_err(x, xlabel, xfrm, errs, stds, s1 = 'conventional', s2 = 'moment'):
    
    fig, ax = plt.subplots(1,3, sharex = True, figsize = (12,4), dpi = 500)
    
    [xa,xb,xc] = ax
    ylabels = ['k$_1$', 'k$_{2,nr}$', 'k$_3$']
    dx = x.max() - x.min()
    for i, (xx,yl) in enumerate(zip(ax, ylabels)):
        
        sc_kwargs['color'] = std_colors[0]
        lbl1 = 'Conventional' if i == 0 else None
        lbl2 = 'Proposed' if i == 0 else None
        y1 = errs[s1][:,i]
        y2 = errs[s2][:,i]
        xx.scatter(  x, y1, label = lbl1, **sc_kwargs)
        xx.errorbar( x, y1, yerr = stds[s1][:,i], **eb_kwargs)     
        
        sc_kwargs['color'] = std_colors[1]
        
        xx.scatter(  x, y2,label = lbl2, **sc_kwargs)
        xx.errorbar( x, y2, yerr = stds[s2][:,i], **eb_kwargs)   
        
        ymax = max(y1.max(), y2.max())
        ymin = min(y1.min(), y2.min())
        dy = ymax - ymin
        
        make_pretty(xx, xlabel = xlabel, xfrm = xfrm, ylabel = f"Estimated {yl} Error (%)",
                        yfrm = '%i')
        xx.set_ylim(ymin-0.05*dy, ymax + 0.05*dy)
        xx.set_xlim(x.min()-0.05*dx,x.max() + 0.05 * dx)
    fig.legend(frameon = False, prop = FontLeg, bbox_to_anchor = (0.05,0.99), loc = 'lower left',
               ncols = 2)
    fig.tight_layout()
    
#%% Section 6. ML Training
def learningCurve(train, val, save_ = False, PATH = '', close_ = False):
    fig, ax = plt.subplots(1,1,dpi = 400,figsize = (5,4))
    epochs = np.arange(len(train))
    ax.plot(epochs, train, color = std_colors[0], linewidth = 2, label = 'Training')
    ax.plot(epochs, val,   color = std_colors[1], linewidth = 2, label = 'Validation')
    
    ax.legend(frameon = False, prop = FontLeg, bbox_to_anchor = (1,1), loc = 'upper right')
    
    make_pretty( ax, xlabel = 'Epochs', ylabel = 'Loss', xfrm = '%i', yfrm = '%.3f')
    
    ymax = max(train.max(), val.max())
    ymin = min(train.min(), val.min())
    dy = ymax - ymin
    ax.set_xlim(get_lim(epochs, buffer = 0))
    ax.set_ylim(ymin - 0.05 * dy, ymax + 0.05*dy)
    
    fig.tight_layout()
    
    if save_ and PATH != '':
        plt.savefig(PATH + 'total.png')
        
        if close_: 
            plt.close(fig)

def _per_param_learning(df_tpp, df_vpp, params = ['T', 'dmu', 'Eg', 'sx',  'sc', 'thickness'],
                        save_ = False, PATH = '', close_ = False):
    
    Np = len(params)
    if Np % 2 == 0 and 4 <= Np <= 10:
        nrow, ncol = 2, int(Np/2) 
        figsize    = (4 + 2 * ncol, 6)
    elif Np % 3 == 0 and Np > 3:
        nrow, ncol = 3, int(Np/3)
        figsize = (4 + 2* ncol, 8)
    elif Np <= 5:
        nrow, ncol = 1, Np
    else:
        raise ValueError
    
    fig, ax = plt.subplots(nrow,ncol,dpi = 400,figsize = figsize,sharex = True)    

    x_labels = {
        'T' :  { 'xlbl': 'T (K)', 'form': '%i'},
        'T_0':  { 'xlbl': 'T$_1$ (K)', 'form': '%i'},
        'T_1':  { 'xlbl': 'T$_2$ (K)', 'form': '%i'},
        'T_2':  { 'xlbl': 'T$_3$ (K)', 'form': '%i'},
        'T_3':  { 'xlbl': 'T$_4$ (K)', 'form': '%i'},
        'T_4':  { 'xlbl': 'T$_5$ (K)', 'form': '%i'},
        'Tlat_0':  { 'xlbl': 'T$_{lat,1}$ (K)', 'form': '%i'},
        'Tlat_1':  { 'xlbl': 'T$_{lat,2}$ (K)', 'form': '%i'},
        'Tlat_2':  { 'xlbl': 'T$_{lat,3}$ (K)', 'form': '%i'},
        'Tlat_3':  { 'xlbl': 'T$_{lat,4}$ (K)', 'form': '%i'},
        'Tlat_4':  { 'xlbl': 'T$_{lat,5}$ (K)', 'form': '%i'},
        'dmu': { 'xlbl': '$\Delta\mu$ (eV)', 'form': '%.2f' },
        'dmu_0': { 'xlbl': '$\Delta\mu_1$ (eV)', 'form': '%.2f' },
        'dmu_1': { 'xlbl': '$\Delta\mu_2$ (eV)', 'form': '%.2f' },
        'dmu_2': { 'xlbl': '$\Delta\mu_3$ (eV)', 'form': '%.2f' },
        'dmu_3': { 'xlbl': '$\Delta\mu_4$ (eV)', 'form': '%.2f' },
        'dmu_4': { 'xlbl': '$\Delta\mu_5$ (eV)', 'form': '%.2f' },
        'k1':  { 'xlbl': 'log(k$_1$) (s$^{-1}$)', 'form': '%i'},
        'k2_nr':{ 'xlbl': 'log(k$_{2,nr}$) (m$^{3}$ s$^{-1}$)', 'form': '%i'},
        'k3': { 'xlbl': 'log(k$_3$) (m$^{6}$ s$^{-1}$)', 'form': '%i'},
        'qv': { 'xlbl': 'log(q$_v$) (W m$^{-2}$ K$^{-1}$)', 'form': '%.1f'},
        'sigma0': {'xlbl': '$\sigma_0$ (eV)', 'form': '%.3f'},
        'ELO': {'xlbl': '$\hbar\omega_{LO}$ (eV)', 'form': '%.3f'},
        'Gop': {'xlbl': '$\Gamma_{LO}$ (eV K$^{-1}$)', 'form': '%.3f'},
        'gnn': {'xlbl': 'log($\gamma_{nn}$) (eV cm$^{1.5}$)', 'form': '%i'},
        'Eg':  { 'xlbl': 'E$_g$ (eV)', 'form' : '%.2f'},
        'sx':  { 'xlbl': '$\sigma_x$ (eV)', 'form' : '%.3f'},
        'sc':  { 'xlbl': '$\sigma_c$ (eV)', 'form' : '%.3f'},
        'thickness': { 'xlbl': 'd (nm)', 'form' : '%i'},
        'Ax':  { 'xlbl': 'A$_X$', 'form' : '%.2f'},
        'Ac':  { 'xlbl': 'A$_C$', 'form' : '%.2f'},
        'Ry':  { 'xlbl': 'R$_y$ (eV)', 'form' : '%.3f'}, 
        'Ap':  { 'xlbl': 'A$_p$', 'form': '%.2f' },
        'Ep':  { 'xlbl': 'E$_p$ (eV)', 'form': '%.2f' },
        'ef':  { 'xlbl': 'ε$_∞$', 'form': '%.2f' },
        'E1':  { 'xlbl': 'E$_1$ (eV)', 'form': '%.2f' },
        'A1':  { 'xlbl': 'A$_1$', 'form': '%.2f' },
        'C1':  { 'xlbl': '$\Gamma_1$ (eV)', 'form': '%.2f' },
        'E2':  { 'xlbl': 'E$_2$ (eV)', 'form': '%.2f' },
        'A2':  { 'xlbl': 'A$_2$', 'form': '%.2f' },
        'C2':  { 'xlbl': '$\Gamma_2$ (eV)', 'form': '%.2f' },    
        }
    
    for i, (xx, p) in enumerate((zip(ax.flat, params))):
        train, val = df_tpp[p], df_vpp[p]
        epochs = np.arange(len(train))
        lbl1 = 'Training' if i == 0 else None
        lbl2 = 'Validation' if i == 0 else None
        xx.plot(epochs, train, color = std_colors[0], linewidth = 2, label = lbl1)
        xx.plot(epochs, val,   color = std_colors[1], linewidth = 2, label = lbl2)
        
    fig.legend(frameon = False, bbox_to_anchor = (1,1), loc = 'upper left',
               prop = FontLeg)
    
    for i in range(2):
        xlbl = 'Epoch' if i == 1 else None
        for j in range(3):
            ylbl = 'Loss' if j == 0 else None
            make_pretty(ax[i,j], xlabel = xlbl, ylabel = ylbl, xfrm = '%i',
                            yfrm = '%.3f')
            ax[i,j].set_ylim(0,1)
    ax[1,0].set_xlim(get_lim(epochs, buffer = 0))
    fig.tight_layout()
    
    if save_ and PATH != '':
        plt.savefig(PATH + 'per_param_learning.png')
        
        if close_: 
            plt.close(fig)

def _per_param_density(Y0, Y, R2 = None, params = ['T','dmu','Eg', 'sx','sc','thickness'],
                       save_ = False, PATH = '', close_ = False):
    Np = len(params)
    if Np % 2 == 0 and 4 <= Np <= 10:
        nrow, ncol = 2, int(Np/2) 
        figsize    = (4 + 2 * ncol, 6)
    elif Np % 3 == 0 and Np > 3:
        nrow, ncol = 3, int(Np/3)
        figsize = (4 + 2* ncol, 8)
    elif Np <= 5:
        nrow, ncol = 1, Np
        figsize = (Np *3, 4)
    else:
        raise ValueError
    
    fig = plt.figure(dpi = 400,figsize = figsize)   
    
    width_ratios = [1 for _ in range(ncol)] + [0.075]
    gs = gridspec.GridSpec(nrow, ncol+1, width_ratios=width_ratios, wspace=0.2)

    ax = [fig.add_subplot(gs[i//ncol, i%ncol]) for i in range(nrow * ncol)]
    cbar_ax = fig.add_subplot(gs[:, ncol])
    
    x_labels = {
        'T' :  { 'xlbl': 'T (K)', 'form': '%i'},
        'T_0':  { 'xlbl': 'T$_1$ (K)', 'form': '%i'},
        'T_1':  { 'xlbl': 'T$_2$ (K)', 'form': '%i'},
        'T_2':  { 'xlbl': 'T$_3$ (K)', 'form': '%i'},
        'T_3':  { 'xlbl': 'T$_4$ (K)', 'form': '%i'},
        'T_4':  { 'xlbl': 'T$_5$ (K)', 'form': '%i'},
        'Tlat_0':  { 'xlbl': 'T$_{lat,1}$ (K)', 'form': '%i'},
        'Tlat_1':  { 'xlbl': 'T$_{lat,2}$ (K)', 'form': '%i'},
        'Tlat_2':  { 'xlbl': 'T$_{lat,3}$ (K)', 'form': '%i'},
        'Tlat_3':  { 'xlbl': 'T$_{lat,4}$ (K)', 'form': '%i'},
        'Tlat_4':  { 'xlbl': 'T$_{lat,5}$ (K)', 'form': '%i'},
        'dmu': { 'xlbl': '$\Delta\mu$ (eV)', 'form': '%.2f' },
        'dmu_0': { 'xlbl': '$\Delta\mu_1$ (eV)', 'form': '%.2f' },
        'dmu_1': { 'xlbl': '$\Delta\mu_2$ (eV)', 'form': '%.2f' },
        'dmu_2': { 'xlbl': '$\Delta\mu_3$ (eV)', 'form': '%.2f' },
        'dmu_3': { 'xlbl': '$\Delta\mu_4$ (eV)', 'form': '%.2f' },
        'dmu_4': { 'xlbl': '$\Delta\mu_5$ (eV)', 'form': '%.2f' },
        'k1':  { 'xlbl': 'log(k$_1$) (s$^{-1}$)', 'form': '%i'},
        'k2_nr':{ 'xlbl': 'log(k$_{2,nr}$) (m$^{3}$ s$^{-1}$)', 'form': '%i'},
        'k3': { 'xlbl': 'log(k$_3$) (m$^{6}$ s$^{-1}$)', 'form': '%i'},
        'qv': { 'xlbl': 'log(q$_v$) (W m$^{-2}$ K$^{-1}$)', 'form': '%.1f'},
        'sigma0': {'xlbl': '$\sigma_0$ (eV)', 'form': '%.3f'},
        'ELO': {'xlbl': '$\hbar\omega_{LO}$ (eV)', 'form': '%.3f'},
        'Gop': {'xlbl': '$\Gamma_{LO}$ (eV K$^{-1}$)', 'form': '%.3f'},
        'gnn': {'xlbl': 'log($\gamma_{nn}$) (eV cm$^{1.5}$)', 'form': '%i'},
        'Eg':  { 'xlbl': 'E$_g$ (eV)', 'form' : '%.2f'},
        'sx':  { 'xlbl': '$\sigma_x$ (eV)', 'form' : '%.3f'},
        'sc':  { 'xlbl': '$\sigma_c$ (eV)', 'form' : '%.3f'},
        'thickness': { 'xlbl': 'd (nm)', 'form' : '%i'},
        'Ax':  { 'xlbl': 'A$_X$', 'form' : '%.2f'},
        'Ac':  { 'xlbl': 'A$_C$', 'form' : '%.2f'},
        'Ry':  { 'xlbl': 'R$_y$ (eV)', 'form' : '%.3f'}, 
        'Ap':  { 'xlbl': 'A$_p$', 'form': '%.2f' },
        'Ep':  { 'xlbl': 'E$_p$ (eV)', 'form': '%.2f' },
        'ef':  { 'xlbl': 'ε$_∞$', 'form': '%.2f' },
        'E1':  { 'xlbl': 'E$_1$ (eV)', 'form': '%.2f' },
        'A1':  { 'xlbl': 'A$_1$', 'form': '%.2f' },
        'C1':  { 'xlbl': '$\Gamma_1$ (eV)', 'form': '%.2f' },
        'E2':  { 'xlbl': 'E$_2$ (eV)', 'form': '%.2f' },
        'A2':  { 'xlbl': 'A$_2$', 'form': '%.2f' },
        'C2':  { 'xlbl': '$\Gamma_2$ (eV)', 'form': '%.2f' },    
        }

    for i, (xx, p) in enumerate((zip(ax, params))):
        ylbl = 'Predicted' if i % ncol == 0 else None
        xls_ = x_labels[p]
        densityScatterPlot(Y0[p], Y[p], ax = xx, fig = fig, xyfrm = xls_['form'],
                           xlabel = xls_['xlbl'], ylabel = ylbl, cbar_ax = cbar_ax,
                           add_cbar_to_ax = False, 
                           add_cbar_to_fig = p == params[-1])
        xx.text(Y0[p].min(), Y[p].max(), f"R$^2=${R2[p]: .3f}", va = 'top', 
                ha = 'left', fontdict = FontMed)
        
    gs.tight_layout(fig)
    
    if save_ and PATH != '':
        name_ = 'pp_density_'+'_'.join(params)+'.png'
        plt.savefig(PATH + name_)
        
        if close_: 
            plt.close(fig)
