import datetime
import fabric.functions as fn
import logging


udf = fn.UserDataFunctions()

@udf.function()
def validate_credit_card(ccnumber: str) -> dict:
    
    logging.info('validate_credit_card function triggered.')

    
    if not ccnumber:
        status = "invalid"
        message = "Credit card ID is empty"
    else:
        
        cc_clean = ccnumber.replace(" ", "").replace("-", "")

        
        if not cc_clean:
            status = "invalid"
            message = "Credit card ID is empty"
        
        elif not cc_clean.isdigit():
            status = "invalid"
            message = "Credit card ID contains invalid characters"
        else:
            
            length = len(cc_clean)

            
            if length < 13 or length > 16:
                status = "invalid"
                message = "Credit card ID length is invalid"
            else:
                status = "valid"
                message = "Credit card ID length is valid"

    
    result = {
        "credit_card_id": ccnumber,
        "status": status,
        "message": message,
        "checked_at": str(datetime.datetime.now())
    }

    return result
