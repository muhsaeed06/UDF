CREATE TABLE [dbo].[Products] (
    [ProductID]       INT             IDENTITY (1, 1) NOT NULL,
    [ProductName]     VARCHAR (100)   NOT NULL,
    [SupplierID]      INT             NULL,
    [CategoryID]      INT             NULL,
    [QuantityPerUnit] VARCHAR (50)    NULL,
    [UnitPrice]       DECIMAL (10, 2) NOT NULL,
    [UnitsInStock]    INT             NULL,
    [UnitsOnOrder]    INT             NULL,
    [ReorderLevel]    INT             NULL,
    [Discontinued]    BIT             NULL,
    [Discount]        DECIMAL (5, 2)  NULL,
    PRIMARY KEY CLUSTERED ([ProductID] ASC)
);


GO

