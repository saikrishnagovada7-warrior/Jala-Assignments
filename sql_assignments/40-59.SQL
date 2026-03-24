40. Find all pairs of customers served by a single salesperson
    SELECT A.CNAME, B.CNAME, A.SNUM
    FROM CUST A, CUST B
    WHERE A.SNUM = B.SNUM AND A.CNUM < B.CNUM;

41. Produce all pairs of salespeople living in the same city without duplicates
    SELECT A.SNAME, B.SNAME, A.CITY
    FROM SALESPEOPLE A, SALESPEOPLE B
    WHERE A.CITY = B.CITY AND A.SNUM < B.SNUM;

42. Produce all pairs of orders by the same customer without duplicates
    SELECT A.ONUM, B.ONUM, A.CNUM
    FROM ORDERS A, ORDERS B
    WHERE A.CNUM = B.CNUM AND A.ONUM < B.ONUM;

43. Produce names and cities of all customers with the same rating as Hoffman
    SELECT CNAME, CITY
    FROM CUST
    WHERE RATING = (SELECT RATING FROM CUST WHERE CNAME = 'Hoffman');

44. Extract all the orders of Motika
    SELECT *
    FROM ORDERS
    WHERE SNUM = (SELECT SNUM FROM SALESPEOPLE WHERE SNAME = 'Motika');

45. All orders credited to the same salesperson who services Hoffman
    SELECT *
    FROM ORDERS
    WHERE SNUM = (SELECT SNUM FROM CUST WHERE CNAME = 'Hoffman');

46. All orders greater than the average for Oct 4
    SELECT *
    FROM ORDERS
    WHERE AMT > (SELECT AVG(AMT) FROM ORDERS WHERE ODATE = '1994-10-04');

47. Find average commission of salespeople in London
    SELECT AVG(COMM)
    FROM SALESPEOPLE
    WHERE CITY = 'London';

48. Find all orders attributed to salespeople servicing customers in London
    SELECT *
    FROM ORDERS
    WHERE SNUM IN (SELECT SNUM FROM CUST WHERE CITY = 'London');

49. Extract commissions of all salespeople servicing customers in London
    SELECT DISTINCT S.COMM
    FROM SALESPEOPLE S
    JOIN CUST C ON S.SNUM = C.SNUM
    WHERE C.CITY = 'London';

50. Find all customers whose cnum is 1000 above the snum of Serres
    SELECT *
    FROM CUST
    WHERE CNUM = (SELECT SNUM + 1000 FROM SALESPEOPLE WHERE SNAME = 'Serres');

51. Count the customers with rating above San Jose average
    SELECT COUNT(*)
    FROM CUST
    WHERE RATING > (SELECT AVG(RATING) FROM CUST WHERE CITY = 'San Jose');

52. Obtain all orders for the customer named Cisnerous
    SELECT *
    FROM ORDERS
    WHERE CNUM = (SELECT CNUM FROM CUST WHERE CNAME = 'Cisnerous');

53. Produce the names and rating of all customers who have above average orders
    SELECT C.CNAME, C.RATING
    FROM CUST C
    JOIN ORDERS O ON C.CNUM = O.CNUM
    GROUP BY C.CNAME, C.RATING
    HAVING AVG(O.AMT) > (SELECT AVG(AMT) FROM ORDERS);

54. Find total amount in orders for each salesperson greater than the largest order
    SELECT SNUM, SUM(AMT)
    FROM ORDERS
    GROUP BY SNUM
    HAVING SUM(AMT) > (SELECT MAX(AMT) FROM ORDERS);

55. Find all customers with orders on Oct 3
    SELECT DISTINCT C.*
    FROM CUST C
    JOIN ORDERS O ON C.CNUM = O.CNUM
    WHERE O.ODATE = '1994-10-03';

56. Find names and numbers of all salespeople who have more than one customer
    SELECT SNUM, SNAME
    FROM SALESPEOPLE
    WHERE SNUM IN (SELECT SNUM FROM CUST GROUP BY SNUM HAVING COUNT(*) > 1);

57. Check if the correct salesperson was credited with each sale
    SELECT *
    FROM ORDERS O
    JOIN CUST C ON O.CNUM = C.CNUM
    WHERE O.SNUM = C.SNUM;

58. Find all orders with above average amounts for their customers
    SELECT *
    FROM ORDERS O
    WHERE AMT > (SELECT AVG(AMT) FROM ORDERS WHERE CNUM = O.CNUM);

59. Find sum of amounts grouped by date where sum is at least 2000 above max amount
    SELECT ODATE, SUM(AMT)
    FROM ORDERS
    GROUP BY ODATE
    HAVING SUM(AMT) >= (SELECT MAX(AMT) FROM ORDERS) + 2000;
