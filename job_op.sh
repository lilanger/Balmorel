# call in terminal with: bash job_op.sh
# Each job is named after its scenario (-J overrides #BSUB -J in submit_op.sh), so bjobs shows which is which.
for s in \
"Ref_WY03_op" \
"Ref_WY10_op" \
"Ref_WY12_op" \
"Ref_WY15_op" \
"LT_WY03_op" \
"LT_WY10_op" \
"LT_WY12_op" \
"LT_WY15_op" \
"PG_WY03_op" \
"PG_WY10_op" \
"PG_WY12_op" \
"PG_WY15_op" \
; do
   bsub -J $s -env scenario=$s < submit_op.sh
done

# CR runs were submitted earlier (jobs 29926084-87); add them back here to rerun:
#"CR_WY03_op" \
#"CR_WY10_op" \
#"CR_WY12_op" \
#"CR_WY15_op" \
