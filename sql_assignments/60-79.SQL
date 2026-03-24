60. Find names and numbers of all customers with ratings equal to the maximum for their city
    SELECT CNUM, CNAME
    FROM CUST C
    WHERE RATING = (SELECT MAX(RATING) FROM CUST WHERE CITY = C.CITY);

61. Find all salespeople who have customers in their cities who they don’t service
    SELECT *
    FROM SALESPEOPLE S
    WHERE EXISTS (
    SELECT 1 FROM CUST C
    WHERE C.CITY = S.CITY AND C.SNUM <> S.SNUM
    );

62. Extract cnum, cname and city from customer table if one or more customers are located in San Jose
    SELECT CNUM, CNAME, CITY
    FROM CUST
    WHERE EXISTS (SELECT 1 FROM CUST WHERE CITY = 'San Jose');

63. Find salespeople numbers who have multiple customers
    SELECT SNUM
    FROM CUST
    GROUP BY SNUM
    HAVING COUNT(*) > 1;

64. Find salespeople number, name and city who have multiple customers
    SELECT S.SNUM, S.SNAME, S.CITY
    FROM SALESPEOPLE S
    JOIN CUST C ON S.SNUM = C.SNUM
    GROUP BY S.SNUM, S.SNAME, S.CITY
    HAVING COUNT(C.CNUM) > 1;

65. Find salespeople who serve only one customer
    SELECT SNUM
    FROM CUST
    GROUP BY SNUM
    HAVING COUNT(*) = 1;

66. Extract rows of all salespeople with more than one current order
    SELECT SNUM
    FROM ORDERS
    GROUP BY SNUM
    HAVING COUNT(*) > 1;

67. Find all salespeople who have customers with a rating of 300 using EXISTS
    SELECT *
    FROM SALESPEOPLE S
    WHERE EXISTS (
    SELECT 1 FROM CUST C
    WHERE C.SNUM = S.SNUM AND C.RATING = 300
    );

68. Find all salespeople who have customers with a rating of 300 using JOIN
    SELECT DISTINCT S.*
    FROM SALESPEOPLE S
    JOIN CUST C ON S.SNUM = C.SNUM
    WHERE C.RATING = 300;

69. Select all salespeople with customers located in their cities who are not assigned to them
    SELECT *
    FROM SALESPEOPLE S
    WHERE EXISTS (
    SELECT 1 FROM CUST C
    WHERE C.CITY = S.CITY AND C.SNUM <> S.SNUM
    );

70. Extract from customers every customer assigned to a salesperson who has another customer with orders
    SELECT *
    FROM CUST C
    WHERE EXISTS (
    SELECT 1 FROM CUST C2
    WHERE C2.SNUM = C.SNUM AND C2.CNUM <> C.CNUM
    AND EXISTS (
    SELECT 1 FROM ORDERS O WHERE O.CNUM = C2.CNUM
    )
    );

71. Find salespeople with customers located in their cities using IN
    SELECT *
    FROM SALESPEOPLE
    WHERE SNUM IN (SELECT SNUM FROM CUST WHERE CITY = SALESPEOPLE.CITY);

72. Find all salespeople for whom there are customers that follow them alphabetically using EXISTS
    SELECT *
    FROM SALESPEOPLE S
    WHERE EXISTS (
    SELECT 1 FROM CUST C
    WHERE C.CNAME > S.SNAME
    );

73. Select customers who have a greater rating than any customer in Rome
    SELECT *
    FROM CUST
    WHERE RATING > (SELECT MAX(RATING) FROM CUST WHERE CITY = 'Rome');

74. Select all orders with amounts greater than at least one order from Oct 6
    SELECT *
    FROM ORDERS
    WHERE AMT > (SELECT MIN(AMT) FROM ORDERS WHERE ODATE = '1994-10-06');

75. Find all orders with amounts smaller than any amount for a customer in San Jose
    SELECT *
    FROM ORDERS
    WHERE AMT < (SELECT MIN(AMT) FROM ORDERS WHERE CNUM IN (SELECT CNUM FROM CUST WHERE CITY = 'San Jose'));

76. Select customers whose ratings are higher than every customer in Paris
    SELECT *
    FROM CUST
    WHERE RATING > (SELECT MAX(RATING) FROM CUST WHERE CITY = 'Paris');

77. Select all customers whose ratings are equal to or greater than any of Serres
    SELECT *
    FROM CUST
    WHERE RATING >= (SELECT MIN(RATING) FROM CUST WHERE SNUM = (SELECT SNUM FROM SALESPEOPLE WHERE SNAME = 'Serres'));

78. Find all salespeople who have no customers located in their city
    SELECT *
    FROM SALESPEOPLE S
    WHERE NOT EXISTS (
    SELECT 1 FROM CUST C
    WHERE C.CITY = S.CITY
    );

79. Find all orders for amounts greater than any for the customers in London
    SELECT *
    FROM ORDERS
    WHERE AMT > (SELECT MAX(AMT) FROM ORDERS WHERE CNUM IN (SELECT CNUM FROM CUST WHERE CITY = 'London'));
