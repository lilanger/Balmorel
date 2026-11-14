# call in terminal with: bash job.sh
# Each job is named after its scenario (-J overrides #BSUB -J in submit.sh), so bjobs shows which is which.
for s in \
"Ref" \
"CostRed" \
"LocalTech" \
"PolicyGoals" \
; do
   bsub -J $s -env scenario=$s < submit.sh
done

#"8x56" \
#"8x56_CostRed" \
#"8x56_NewTech" \
#"8x56_SetPlan1" \
#"8x56_SetPlan2" 