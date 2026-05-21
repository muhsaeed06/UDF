# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {}
# META }

# CELL ********************

# Get function for same workspace.
fcreditcard = notebookutils.udf.getFunctions('fn_discount_new_pip')

#Sample function calling if it is from other workspace.
###myFunctions = notebookutils.udf.getFunctions('UDFItemName', 'workspaceId')


result = fcreditcard.write_one_to_sql_db(discount='1',productId='1')

display(fcreditcard.functionDetails)
display(result)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# invalid value
result = fcreditcard.validate_credit_card(ccnumber='abc')
display(result)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# Empty value
result = fcreditcard.validate_credit_card(ccnumber='')
display(result)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
