80. Find all salespeople and customers located in London
    SELECT S.SNAME, C.CNAME
    FROM SALESPEOPLE S
    JOIN CUST C ON S.CITY = C.CITY
    WHERE S.CITY = 'London';

81. For every salesperson, dates on which highest and lowest orders were brought
    SELECT SNUM, ODATE, AMT
    FROM ORDERS
    WHERE (SNUM, AMT) IN (
    SELECT SNUM, MAX(AMT) FROM ORDERS GROUP BY SNUM
    UNION
    SELECT SNUM, MIN(AMT) FROM ORDERS GROUP BY SNUM
    );

82. List all salespeople and indicate those who don’t have customers in their cities as well as those who do
    SELECT S.SNAME,
    CASE
    WHEN EXISTS (SELECT 1 FROM CUST C WHERE C.CITY = S.CITY)
    THEN 'Has Customer'
    ELSE 'No Customer'
    END
    FROM SALESPEOPLE S;

83. Append strings to indicate whether a salesperson was matched to a customer in his city
    SELECT S.SNAME,
    CASE
    WHEN EXISTS (SELECT 1 FROM CUST C WHERE C.CITY = S.CITY AND C.SNUM = S.SNUM)
    THEN 'Matched'
    ELSE 'Not Matched'
    END
    FROM SALESPEOPLE S;

84. Create a union showing customers with High Rating and Low Rating
    SELECT CNAME, CITY, RATING, 'High Rating'
    FROM CUST
    WHERE RATING >= 200
    UNION
    SELECT CNAME, CITY, RATING, 'Low Rating'
    FROM CUST
    WHERE RATING < 200;

85. Produce name and number of each salesperson and customer with more than one order
    SELECT S.SNAME, S.SNUM
    FROM SALESPEOPLE S
    JOIN ORDERS O ON S.SNUM = O.SNUM
    GROUP BY S.SNAME, S.SNUM
    HAVING COUNT(O.ONUM) > 1
    UNION
    SELECT C.CNAME, C.CNUM
    FROM CUST C
    JOIN ORDERS O ON C.CNUM = O.CNUM
    GROUP BY C.CNAME, C.CNUM
    HAVING COUNT(O.ONUM) > 1;

86. Form union of salespeople, customers and orders for San Jose and Oct 3
    SELECT SNUM FROM SALESPEOPLE WHERE CITY = 'San Jose'
    UNION
    SELECT CNUM FROM CUST WHERE CITY = 'San Jose'
    UNION ALL
    SELECT ONUM FROM ORDERS WHERE ODATE = '1994-10-03';

87. Produce all salespeople in London who had at least one customer there
    SELECT *
    FROM SALESPEOPLE S
    WHERE CITY = 'London'
    AND EXISTS (SELECT 1 FROM CUST C WHERE C.SNUM = S.SNUM AND C.CITY = 'London');

88. Produce all salespeople in London who did not have customers there
    SELECT *
    FROM SALESPEOPLE S
    WHERE CITY = 'London'
    AND NOT EXISTS (SELECT 1 FROM CUST C WHERE C.SNUM = S.SNUM AND C.CITY = 'London');

89. Show salespeople matched with customers including those without customers
    SELECT S.SNAME, C.CNAME
    FROM SALESPEOPLE S
    LEFT JOIN CUST C ON S.SNUM = C.SNUM
    UNION
    SELECT S.SNAME, C.CNAME
    FROM SALESPEOPLE S
    RIGHT JOIN CUST C ON S.SNUM = C.SNUM;
