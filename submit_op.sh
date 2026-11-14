#!/bin/sh 
### General options 
### -- specify queue --
#BSUB -q hpc
### -- set the job Name -- 
#BSUB -J IA
### -- ask for number of cores (default: 1), 8x16=4,8x32=8
#BSUB -n 6
### -- specify that the cores must be on the same host -- 
#BSUB -R "span[hosts=1]"
### -- specify that we need XXGB of memory per core/slot, 8x56=12
#BSUB -R "rusage[mem=15GB]"
### -- specify that we want the job to get killed if it exceeds XX GB per core/slot-- 200GB
#BSUB -M 15GB
### -- set walltime limit: hh:mm, 8x16,8x32=24, 8x56=48
#BSUB -W 48:00 
### -- set the email address -- 
##BSUB -u lilang@dtu.dk
### -- send notification at start -- 
#BSUB -B
### -- send notification at completion -- 
#BSUB -N
### -- Specify the output and error file. %J is the job-id -- 
### -- -o and -e mean append, -oo and -eo mean overwrite -- 
#BSUB -o output/output_%J.out 

# call in terminal with: bsub -env scenario="folder_name" < submit.sh

echo "${scenario}"

cd $scenario/model
#/appl/gams/37.1.0/gams Balmorel     --scenario_name $scenario threads=$LSB_DJOB_NUMPROC 
# limrow=0 limcol=0: no equation/column listing in the .lst (otherwise ~1.2 GB per run)
/appl/gams/50.4.1/gams Balmorel     --scenario_name $scenario threads=$LSB_DJOB_NUMPROC limrow=0 limcol=0 --USEOPTIONFILE=2

