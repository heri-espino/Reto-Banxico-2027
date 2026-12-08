library(fpp2)
library(tseries)
library(ggplot2)
library(forecast)
library(fma)
library(expsmooth)
library(nortest)
library(lmtest)
library(car)
library(MASS)
library(dplyr)

setwd("C:/Users/hecto/Downloads/Distribución Muestral")

data<-read.csv("Inflacion mensual interanual.csv")
A<-dim(data)[1]-6*12
B<-dim(data)[1]
data<-data[A:B,2]

#Convertimos la serie a serie de tiempo
infs<-ts(data, start = c(2017,12), frequency = 12)
plot(infs,  type = "l", xlab = "Tiempo",ylab=" ", main = "Inflación (INF)")
SA<-auto.arima(infs)
forecast(SA)
