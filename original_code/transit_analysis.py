# -*- coding: utf-8 -*-
"""
Created on Fri Nov 10 11:34:31 2023

@author: Anika Nath
"""
import csv
import statistics
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm

with open(r"WASP-2b data - Table.xls.csv", 'r') as f:
    flux_T1_row = 18
    rel_flux_T1 = []
    flux_T1_err_row = 25
    rel_flux_T1_err = []
    flux_T1_SNR_row = 31
    rel_flux_T1_SNR = []
    C2_row = 19
    C3_row = 20
    C3_err_row = 27
    C4_row = 21
    C5_row = 22
    C6_row = 23
    C2=[]
    C3=[]
    C3_err = []
    C4=[]
    C5=[]
    C6=[]

    JD_row = 4
    JD = []
    next(f)

    for line in f:
        rel_flux_T1.append(float(line.split(',')[flux_T1_row]))
        rel_flux_T1_err.append(float(line.split(',')[flux_T1_err_row]))
        rel_flux_T1_SNR.append(float(line.split(',')[flux_T1_SNR_row]))
        C2.append(float(line.split(',')[C2_row]))
        C3.append(float(line.split(',')[C3_row]))
        C3_err.append(float(line.split(',')[C3_err_row]))
        C4.append(float(line.split(',')[C4_row]))
        C5.append(float(line.split(',')[C5_row]))
        C6.append(float(line.split(',')[C6_row]))
        JD.append(float(line.split(',')[JD_row]))

    print("rel_flux =", rel_flux_T1)

    start_jdate = JD[0]

    jd_differences = []
    for date in JD:
        dif_date = date - start_jdate
        jd_differences.append(dif_date)

    hours_since_start = []
    for date in jd_differences:
        hours = date*24
        hours_since_start.append(hours + (34/60))
    print("hours =", hours_since_start)
    x = hours_since_start

    fig1, ax = plt.subplots()

    x_label = "Hours from Midnight [UTC] on 2023-10-24"
    plt.scatter(x, rel_flux_T1)
    plt.title("Initial Relative flux of WASP-2 with two outliers")
    plt.ylabel("Relative flux of WASP-2")
    plt.xlabel(x_label)
    ax.errorbar(x, rel_flux_T1, rel_flux_T1_err, fmt='.')
    print("shapes 0", len(x), len(rel_flux_T1), len(rel_flux_T1_err))

    fig5, ax = plt.subplots()

    x_label = "Hours from Midnight [UTC] on 2023-10-24"
    plt.scatter(x, C2)
    plt.title("Initial Relative flux of C2")
    plt.ylabel("Relative flux of C2")
    plt.xlabel(x_label)

    fig6, ax = plt.subplots()

    x_label = "Hours from Midnight [UTC] on 2023-10-24"
    plt.scatter(x, C3)
    ax.errorbar(x, C3, C3_err, fmt='.', color = '#1f77b495')
    plt.title("Initial Relative flux of C3")
    plt.ylabel("Relative flux of C3")
    plt.xlabel(x_label)

    fig7, ax = plt.subplots()

    x_label = "Hours from Midnight [UTC] on 2023-10-24"
    plt.scatter(x, C4)
    plt.title("Initial Relative flux of C4")
    plt.ylabel("Relative flux of C4")
    plt.xlabel(x_label)

    fig8, ax = plt.subplots()

    x_label = "Hours from Midnight [UTC] on 2023-10-24"
    plt.scatter(x, C5)
    plt.title("Initial Relative flux of C5")
    plt.ylabel("Relative flux of C5")
    plt.xlabel(x_label)

    fig9, ax = plt.subplots()

    x_label = "Hours from Midnight [UTC] on 2023-10-24"
    plt.scatter(x, C6)
    plt.title("Initial Relative flux of C6")
    plt.ylabel("Relative flux of C6")
    plt.xlabel(x_label)

    print("Outlier 1")
    max_flux = max(rel_flux_T1)
    print("max flux =", max_flux)
    mean = statistics.mean(rel_flux_T1)
    print("mean =", mean)
    stdev = statistics.stdev(rel_flux_T1)
    print("stdev =", stdev)
    t = abs((max_flux - mean)/stdev)
    print("t =", t)
    #t = 6.1541

    x_t = np.linspace(-t, t, 100)
    y = norm.pdf(x_t)
    p = np.trapz(y, x=x_t)
    print("P = {:.2f}".format(p))
    print("alpha = {:.2f}".format(1 - p))
    print()

    #P = 1.00
    #alpha = 1 - P = 0.00
    #alpha < 0.01: the results show, at the highly significant,
    #>99% confidence level, that the point which had the greatest flux
    #was drawn from a different distribution than the rest of the points

    i = np.argmax(rel_flux_T1)
    rel_flux_T1.remove(max_flux)
    x.pop(i)
    rel_flux_T1_err.pop(i)
    print("shapes 1", len(x), len(rel_flux_T1), len(rel_flux_T1_err))

    #Outlier #2
    print("Outlier 2")
    max_flux = max(rel_flux_T1)
    print("max flux =", max_flux)
    mean = statistics.mean(rel_flux_T1)
    print("mean =", mean)
    stdev = statistics.stdev(rel_flux_T1)
    print("stdev =", stdev)
    t = abs((max_flux - mean)/stdev)
    print("t =", t)
    #t = 6.1541

    x_t = np.linspace(-t, t, 100)
    y = norm.pdf(x_t)
    p = np.trapz(y, x=x_t)
    print("P = {:.2f}".format(p))
    print("alpha = {:.2f}".format(1 - p))


    #P = 1.00
    #alpha = 1 - P = 0.00
    #alpha < 0.01: the results show, at the highly significant,
    #>99% confidence level, that the point which had the greatest flux
    #was drawn from a different distribution than the rest of the points

    #fig 2
    fig2, ax = plt.subplots()
    i = np.argmax(rel_flux_T1)
    rel_flux_T1.remove(max_flux)
    x.pop(i)
    rel_flux_T1_err.pop(i)
    print("shapes 2", len(x), len(rel_flux_T1), len(rel_flux_T1_err))

    plt.scatter(x, rel_flux_T1)

    plt.title("Relative flux of WASP-2 with no outliers")
    plt.ylabel("Relative flux of WASP-2")
    plt.xlabel(x_label)
    ax.errorbar(x, rel_flux_T1, rel_flux_T1_err, fmt='.')

    #split data into Usable and Unusable based on noise
    #should I split into 10 parts and plot N=sd^2 for each part?

    #Usable data
    fig4, ax = plt.subplots()
    #3 sigma level => 99% confidence
    #depth = 91.6 ppt (parts per 1000); for Usable detection, noise < depth; signal = 1, so SNR=1/0.091 = about 10.9

    Unusable_start = 56
    SNR_5_Usable = statistics.mean(rel_flux_T1_SNR[Unusable_start - 5: Unusable_start])
    print("SNR Usable =", SNR_5_Usable)
    SNR_5_Unusable = statistics.mean(rel_flux_T1_SNR[Unusable_start: Unusable_start+5])
    print("SNR Unusable =", SNR_5_Unusable)
    x_Usable = x[:Unusable_start]
    x_Unusable = x[Unusable_start:]
    Usable = rel_flux_T1[:Unusable_start]
    Unusable = rel_flux_T1[Unusable_start:]
    Usable_err = rel_flux_T1_err[:Unusable_start]
    Unusable_err = rel_flux_T1_err[Unusable_start:]

    plt.scatter(x_Usable, Usable, color='#050', label = "Usable Data")
    ax.errorbar(x_Usable, Usable, Usable_err, color="#050", fmt='.')

    #Unusable data
    plt.scatter(x_Unusable, Unusable, color="#c00", label = "Unusable Data")
    ax.errorbar(x_Unusable, Unusable, Unusable_err, color="#c00")
    plt.title("Relative flux of WASP-2 divided into two parts based on the noise")
    plt.ylabel("Relative flux of WASP-2")
    plt.xlabel(x_label)
    ax.legend()

    #split data based on predicted
    start=0
    predicted = 0.61666 + (34/60)
    min_dif = 9999
    v=0
    for (i, val) in enumerate(x_Usable):
        if abs(predicted - val) < min_dif:
            min_dif = abs(predicted - val)
            start = i
            v = val

    print("th", start, "v", v)

    end=0
    predicted = 2.116666 + (34/60)
    min_dif = 9999
    v=0
    for (i, val) in enumerate(x):
        if abs(predicted - val) < min_dif:
            min_dif = abs(predicted - val)
            end = i
            v = val

    print("th", end, "v", v)


    x_pre = x[:start]
    pre = rel_flux_T1[:start]
    pre_err = rel_flux_T1_err[:start]

    x_during = x[start:end]
    during = rel_flux_T1[start:end]
    during_err = rel_flux_T1_err[start:end]

    x_during_Usable = x[start:Unusable_start]
    during_Usable = rel_flux_T1[start:Unusable_start]
    during_Usable_err = rel_flux_T1_err[start:Unusable_start]

    x_during_Unusable = x[Unusable_start:end]
    during_Unusable = rel_flux_T1[Unusable_start:end]
    during_Unusable_err = rel_flux_T1_err[Unusable_start:end]

    x_post = x[end:]
    post = rel_flux_T1[end:]
    post_err = rel_flux_T1_err[end:]

    '''print("Unusable_start", Unusable_start)
    print("end", end)
    print("x_during", x_during, len(x_during))
    print("x_during_Usable", x_during_Usable, len(x_during_Usable))
    '''

    #4 bins with predicted times
    fig11, ax = plt.subplots()
    plt.title("Relative flux of WASP-2 split according to predicted transit time")
    plt.ylabel("Relative flux of WASP-2")
    plt.xlabel(x_label)
    ax.errorbar(x_pre, pre, pre_err, color="#509", fmt='.')
    plt.scatter(x_pre, pre, color="#509", label = "Pre-transit Data")
    ax.errorbar(x_during, during, during_err, color="blue", fmt='.')
    plt.scatter(x_during, during, color='blue', label = "During Transit Data")
    ax.errorbar(x_post, post, post_err, color='#b20', fmt='.')
    plt.scatter(x_post, post, color='#b20', label = "Post-transit Data")
    plt.plot([x[Unusable_start], x[Unusable_start]], [0.155, 0.27], color="#e00", linestyle="--", label = "Divide between Usable \n and Unusable data")
    plt.legend(loc = "upper left")

    #t test

    # Historical limitation: the first comparison uses n_during rather than
    # n_during_Usable in the denominator; the original calculation is retained.
    #pre/during_Usable
    mean_pre = statistics.mean(pre)
    stdev_pre = statistics.stdev(pre)
    n_pre = len(pre)
    err_pre = stdev_pre

    mean_during = statistics.mean(during)
    stdev_during = statistics.stdev(during)
    n_during = len(during)
    err_during = stdev_during

    mean_during_Usable = statistics.mean(during_Usable)
    stdev_during_Usable = statistics.stdev(during_Usable)
    n_during_Usable = len(during_Usable)

    mean_during_Unusable = statistics.mean(during_Unusable)
    stdev_during_Unusable = statistics.stdev(during_Unusable)
    n_during_Unusable = len(during_Unusable)


    t = (abs(mean_pre - mean_during_Usable) / ((stdev_pre**2/n_pre) + (stdev_during_Usable**2/n_during))**0.5)
    print("t pre/during_Usable =", t)

    x_t = np.linspace(-t, t, 100)
    y = norm.pdf(x_t)
    p = np.trapz(y, x=x_t)
    print("P = {:.2f}".format(p))
    print("alpha = {:.2f}".format(1 - p))

    #P = 1.00
    #alpha = 1 - P = 0.00
    #alpha < 0.01: the results show, at the highly significant,
    #>99% confidence level, that the point which had the greatest flux
    #was drawn from a different distribution than the rest of the points

    #pre/entire_during
    t = (abs(mean_pre - mean_during) / ((stdev_pre**2/n_pre) + (stdev_during**2/n_during))**0.5)
    print("t pre/entire_during =", t)

    x_t = np.linspace(-t, t, 100)
    y = norm.pdf(x_t)
    p = np.trapz(y, x=x_t)
    print("P = {:.4f}".format(p))
    print("alpha = {:.4f}".format(1 - p))

    # Historical limitation: this section replaces post-transit data with the
    # unusable subset; interpret subsequent comparisons with that in mind.
    #entire_during/post b/r
    x_post = x_Unusable
    post = Unusable

    mean_post = statistics.mean(post)
    stdev_post = statistics.stdev(post)
    n_post = len(post)

    t = (abs(mean_during - mean_post) / ((stdev_post**2/n_post) + (stdev_during**2/n_during))**0.5)
    print("t entire_during/post =", t)

    x_t = np.linspace(-t, t, 100)
    y = norm.pdf(x_t)
    p = np.trapz(y, x=x_t)
    print("P = {:.2f}".format(p))
    print("alpha = {:.2f}".format(1 - p))

    #during_Unusable/post
    t = (abs(mean_during_Unusable - mean_post) / ((stdev_post**2/n_post) + (stdev_during_Unusable**2/n_during_Unusable))**0.5)
    print("t during_Unusable/post =", t)

    x_t = np.linspace(-t, t, 100)
    y = norm.pdf(x_t)
    p = np.trapz(y, x=x_t)
    print("P = {:.2f}".format(p))
    print("alpha = {:.2f}".format(1 - p))


    #P = 0.92
    #alpha = 1 - P = 0.08
    #alpha < 0.01: the results show, at the highly significant,
    #>99% confidence level, that the point which had the greatest flux
    #was drawn from a different distribution than the rest of the points

    #pre/post
    t = (abs(mean_pre - mean_post) / ((stdev_pre**2/n_pre) + (stdev_post**2/n_post))**0.5)
    print("t pre/post =", t)

    x_t = np.linspace(-t, t, 100)
    y = norm.pdf(x_t)
    p = np.trapz(y, x=x_t)
    print("P = {:.2f}".format(p))
    print("alpha = {:.2f}".format(1 - p))

    #P = 1.00
    #alpha = 1 - P = 0.00
    #alpha < 0.01: the results show, at the highly significant,
    #>99% confidence level, that the point which had the greatest flux
    #was drawn from a different distribution than the rest of the points

    '''plt.scatter(x_pre, pre, color="#509", label = "Pre-Transit Data")
    ax.errorbar(x_pre, pre, pre_err, fmt='.', color = "#509")

    plt.scatter(x_during, during, label = "Data During Transit", color = "blue")
    ax.errorbar(x_during, during, during_err, fmt='.', color = "blue")
    ax.legend()'''

    #during_Usable/during_Unusable
    t = (abs(mean_during_Usable - mean_during_Unusable) / ((stdev_during_Usable**2/n_during_Usable) + (stdev_during_Unusable**2/n_during_Unusable))**0.5)
    print("t during_Usable/during_Unusable =", t)

    x_t = np.linspace(-t, t, 100)
    y = norm.pdf(x_t)
    p = np.trapz(y, x=x_t)
    print("P = {:.2f}".format(p))
    print("alpha = {:.2f}".format(1 - p))

    #P = 1.00
    #alpha = 1 - P = 0.00
    #alpha < 0.01: the results show, at the highly significant,
    #>99% confidence level, that the point which had the greatest flux
    #was drawn from a different distribution than the rest of the points


    #pre and during
    fig5, ax = plt.subplots()

    plt.title("Usable part of the relative flux of WASP-2 divided into pre-transit and during transit")
    plt.ylabel("Relative flux of WASP-2")
    plt.xlabel(x_label)

    plt.scatter(x_pre, pre, color="#509", label = "Pre-Transit Data")
    ax.errorbar(x_pre, pre, pre_err, fmt='.', color = "#509")

    plt.scatter(x_during, during, label = "Data During Transit", color = "blue")
    ax.errorbar(x_during, during, during_err, fmt='.', color = "blue")

    plt.legend(loc = "upper left")


    #mean and SDOM
    fig5, ax = plt.subplots()

    mean_pre_arr = [mean_pre for i in range(len(x_pre))]

    #ax.errorbar(x_pre, pre, pre_err, fmt='.', color = "#ddd")
    plt.scatter(x_pre, pre, color="#509", label = "Pre-Transit Data")
    plt.plot(x_pre, mean_pre_arr, color="#a09", linewidth=3, label = "Pre-transit Mean = {:.3f}".format(mean_pre))
    plt.plot([(x_pre[-1] - x_pre[0])/2 + x_pre[0], (x_pre[-1] - x_pre[0])/2 + x_pre[0]], [mean_pre - (stdev_pre/n_pre**0.5)/2, mean_pre + (stdev_pre/n_pre**0.5)/2], color="#ee0099", linewidth=4)
    print(x_pre[-1]/2)
    depth = 1- (mean_during / mean_pre)
    print(mean_during, mean_pre)
    print("depth = 1 - (mean_during / mean_pre) =", depth)
    std_depth = depth * ((err_during/mean_during)**2 + (err_pre/mean_pre)**2)**0.5
    print("std_depth =", std_depth)
    t_depth = (91.6 - depth)/std_depth
    print("t_depth =", t_depth)

    R = 580297.2
    r = (depth * (R)**2)**0.5  #sqrt(err_depth^2 * (d f(r)/d_depth)**2)
    std_r = (std_depth**2 * (R**2/(4*depth)))**0.5
    #area ratio = % of light blocked = depth; proportional to r^2/R^2
    t_r = (1.04 - r)/(0.06 + std_r) #n1=1 n2=1
    print("radius of WASP_2b =", r, "std_r", std_r, "t_r", t_r)
    mean_during_arr = [mean_during for i in range(len(x_during))]

    plt.scatter(x_during, during, label = "Data During Transit", color = "blue")
    #ax.errorbar(x_during, during, during_err, fmt='.', color = "blue")
    plt.plot(x_during, mean_during_arr, color="#099", linewidth=3, label = "During Transit Mean = {:.3f}".format(mean_during))
    plt.plot([x_pre[-1] + (x_during[-1] - x_pre[-1])/2, x_pre[-1] + (x_during[-1] - x_pre[-1])/2], [mean_during - (stdev_during/n_during**0.5)/2, mean_during + (stdev_during/n_during**0.5)/2], color="#0bb", linewidth=4)

    plt.plot([x_pre[-1] + 0.01, x_pre[-1] + 0.01], [0.185, 0.225], color="#000", linestyle="--", label = "Predicted Ingress")

    #plt.title("Usable part of the relative flux of WASP-2 divided into pre-transit \n and during transit with mean and standard deviation")
    plt.ylabel("Relative flux of WASP-2")
    plt.xlabel(x_label)
    plt.legend(loc = "lower left")
    print("x_unusable start", x[Unusable_start])
    print("dif mean", mean_pre - mean_during_Usable)
