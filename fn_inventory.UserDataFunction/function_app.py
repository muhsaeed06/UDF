import fabric.functions as fn

udf = fn.UserDataFunctions()

@udf.connection(argName="sqlDB", alias="dbsales") 
@udf.function() 
def update_inventory(sqlDB: fn.FabricSqlConnection, unitsToOrder: int, productId: int) -> str: 
    try:
        connection = sqlDB.connect() 
        cursor = connection.cursor() 

        
        select_query = "SELECT UnitsInStock FROM [dbo].[Products] WHERE ProductID = ?"
        cursor.execute(select_query, productId)
        row = cursor.fetchone()
        
        if row is None:
            cursor.close()
            connection.close()
            return f"Product with ID {productId} not found."

        currentStock = row[0]

    
        if currentStock >= unitsToOrder:
            newUnitsInStock = currentStock - unitsToOrder

            update_query = """
                UPDATE [dbo].[Products]
                SET UnitsInStock = ?, 
                    UnitsOnOrder = ?
                WHERE ProductID = ?
            """
            cursor.execute(update_query, (newUnitsInStock, unitsToOrder, productId))
            connection.commit()
            result = f"Order placed:"
        else:
            result = f"Stock low."

        cursor.close()
        connection.close()  
        return result

    except Exception as e:
        return f"Error occurred:"
