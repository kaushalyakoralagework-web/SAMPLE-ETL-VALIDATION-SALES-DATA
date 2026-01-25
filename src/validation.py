import numpy as nd
import pandas as pd
from typing import List,Dict

#standalize validation output
def validation_result(
        name:str,
        status:str,
        severity:str,
        message:str
)->Dict:
    return{
        "Validation":name,
        "Test Status":status,
        "Test Sevirity":severity,
        "Message":message
    }
    
# row count validation

def validate_row_count(df:pd.DataFrame)->Dict:
    if(len(df)==0):
        return{
           "Validation":"Row count validation",
            "Test Status":"FAILED",
            "Test Sevirity":"HIGH",
            "Message":f"data is not found in source file" 
        }  
    else:
        return{
            "Validation":"Row count validation",
            "Test Status":"PASSED",
            "Test Sevirity":"HIGH",
            "Message":f"{len(df)} records are available"
        }  


#sales amount aggreate

def validate_sales_amount(df:pd.DataFrame)->Dict:
    toatal_sales=df["Sales"].sum()
    if(toatal_sales<=0):
        return{
            "Validation":"Sales total validation",
            "Test Status":"FAILED",
            "Test Sevirity":"HIGH",
            "Message":f"source doesn't contain accurate sales information"
        }
    else:
        return{
            "Validation":"Sales total validation",
            "Test Status":"PASSESD",
            "Test Sevirity":"HIGH",
            "Message":f"{toatal_sales} sales added in the source"
        }
# schema validation - missing columns
def validate_all_mandotary_columns_exists(df:pd.DataFrame,expect_columns:List[str])->Dict:
    missing_columns=set(expect_columns)-set(df.columns)
    if missing_columns:
        return{
            "Validation":"Schema validation - Missing columns",
            "Test Status":"FAILED",
            "Test Sevirity":"HIGH",
            "Message":f"missing columns :{missing_columns}"
        }
    else:
        return{
            "Validation":"Schema validation - Missing columns",
            "Test Status":"PASSED",
            "Test Sevirity":"HIGH",
            "Message":f"All the nessary columns are available"
        }
    

    # schema validation - extra columns
def validate_extra_column_exists(df:pd.DataFrame,expect_columns:List[str])->Dict:
    extra_columns = set(df.columns)-set(expect_columns)

    if extra_columns:
        return{
            "Validation":"Schema validation - Extra columns",
            "Test Status":"FAILED",
            "Test Sevirity":"Low",
            "Message":f"missing columns :{extra_columns}"
        }
    else:
        return{
            "Validation":"Schema validation - extra columns",
            "Test Status":"PASSED",
            "Test Sevirity":"Low",
            "Message":f"No extra columns are available"
        }
    

# Null validation

def validate_null_values(df:pd.DataFrame,mandotary_column:List[str])->Dict:
    null_count=df[mandotary_column].isnull().sum()
    failed_columns=null_count[null_count>0]

    if not failed_columns.empty:
        return{
            "Validation":"Null validation",
            "Test Status":"FAILED",
            "Test Sevirity":"HIGH",
            "Message":f"null columns :{failed_columns.to_dict()}"
        }
    else:
        return{
            "Validation":"Null validation",
            "Test Status":"PASSED",
            "Test Sevirity":"HIGH",
            "Message":f"No null values found in manadatory columns"
        }

# validate duplicates

def validate_duplicate_values(df:pd.DataFrame)->Dict:
    duplicate_count=df.duplicated(subset=["Order ID"]).sum()

    if(duplicate_count>0):
        return{
            "Validation":"order id uniqueness validation",
            "Test Status":"FAILED",
            "Test Sevirity":"Medium",
            "Message":f"found {duplicate_count} duplicate order IDs"
        }
    else:
        return{
            "Validation":"duplicate validation",
            "Test Status":"PASSED",
            "Test Sevirity":"Medium",
            "Message":f"No duplicate values found in Order ID column"
        }

def validate_invalid_sales_and_quantities(df:pd.DataFrame)->Dict:
    invalid_rows=df[(df["Sales"]<=0)|(df["Quantity"]<0)]
    if invalid_rows.empty:
        return{
            "Validation":"sales and quantity validation",
            "Test Status":"FAILED",
            "Test Sevirity":"High",
            "Message":f"found invalid sales or quantity counts"
        }
    else:
        return{
            "Validation":"sales and quantity validation",
            "Test Status":"PASSED",
            "Test Sevirity":"High",
            "Message":f"Not found invalid sales or quantity counts"
        }
    

#aggreagate all validations
def run_all_validations(df:pd.DataFrame)->List[Dict]:
    result=[]

    expected_columns=["Row ID","Order ID","Order Date","Ship Date","Ship Mode","Customer ID","Customer Name","Segment","Country","City","State","Postal Code","Region","Product ID","Category","Sub-Category","Product Name","Sales","Quantity","Discount","Profit"]    
    mandatory_columns=["Order ID","Order Date","Ship Date","Ship Mode","Customer ID","Customer Name","Country","City","State","Postal Code","Region","Product ID","Category","Sub-Category","Product Name","Sales","Quantity","Discount","Profit"]  

    result.append(validate_row_count(df))
    result.append(validate_sales_amount(df))
    result.append(validate_all_mandotary_columns_exists(df,expected_columns))
    result.append(validate_extra_column_exists(df,expected_columns))
    result.append(validate_null_values(df,mandatory_columns))
    result.append(validate_duplicate_values(df))  
    result.append(validate_invalid_sales_and_quantities(df))

    return result


    
