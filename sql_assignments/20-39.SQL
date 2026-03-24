20. Largest order taken by each salesperson with order value more than 3000
    SELECT SNUM, MAX(AMT)
    FROM ORDERS
    GROUP BY SNUM
    HAVING MAX(AMT) > 3000;

21. Which day had the highest total amount ordered
    SELECT ODATE, SUM(AMT)
    FROM ORDERS
    GROUP BY ODATE
    ORDER BY SUM(AMT) DESC
    LIMIT 1;

22. Count all orders for Oct 3rd
    SELECT COUNT(*)
    FROM ORDERS
    WHERE ODATE = '1994-10-03';

23. Count the number of different non NULL city values in customers table
    SELECT COUNT(DISTINCT CITY)
    FROM CUST
    WHERE CITY IS NOT NULL;

24. Select each customer’s smallest order
    SELECT CNUM, MIN(AMT)
    FROM ORDERS
    GROUP BY CNUM;

25. First customer in alphabetical order whose name begins with G
    SELECT CNAME
    FROM CUST
    WHERE CNAME LIKE 'G%'
    ORDER BY CNAME
    LIMIT 1;

26. Get the output like For dd/mm/yy there are orders
    SELECT CONCAT('For ', ODATE, ' there are ', COUNT(ONUM), ' orders')
    FROM ORDERS
    GROUP BY ODATE;

27. Assume that each salesperson has a 12 percent commission
    SELECT ONUM, SNUM, AMT * 0.12
    FROM ORDERS;

28. Find highest rating in each city
    SELECT CITY, MAX(RATING)
    FROM CUST
    GROUP BY CITY;

29. Display the totals of orders for each day in descending order
    SELECT ODATE, SUM(AMT)
    FROM ORDERS
    GROUP BY ODATE
    ORDER BY SUM(AMT) DESC;

30. All combinations of salespeople and customers who shared a city
    SELECT S.SNAME, C.CNAME, S.CITY
    FROM SALESPEOPLE S
    JOIN CUST C ON S.CITY = C.CITY;

31. Name of all customers matched with the salespeople serving them
    SELECT C.CNAME, S.SNAME
    FROM CUST C
    JOIN SALESPEOPLE S ON C.SNUM = S.SNUM;

32. List each order number followed by the name of the customer who made the order
    SELECT O.ONUM, C.CNAME
    FROM ORDERS O
    JOIN CUST C ON O.CNUM = C.CNUM;

33. Names of salesperson and customer for each order after the order number
    SELECT O.ONUM, S.SNAME, C.CNAME
    FROM ORDERS O
    JOIN SALESPEOPLE S ON O.SNUM = S.SNUM
    JOIN CUST C ON O.CNUM = C.CNUM;

34. Produce all customers serviced by salespeople with commission above 12 percent
    SELECT *
    FROM CUST
    WHERE SNUM IN (SELECT SNUM FROM SALESPEOPLE WHERE COMM > 0.12);

35. Calculate commission on each order with rating above 100
    SELECT O.ONUM, O.SNUM, O.AMT * S.COMM
    FROM ORDERS O
    JOIN SALESPEOPLE S ON O.SNUM = S.SNUM
    JOIN CUST C ON O.CNUM = C.CNUM
    WHERE C.RATING > 100;

36. Find all pairs of customers having the same rating
    SELECT A.CNAME, B.CNAME, A.RATING
    FROM CUST A, CUST B
    WHERE A.RATING = B.RATING;

37. Find all pairs of customers having the same rating without duplicates
    SELECT A.CNAME, B.CNAME, A.RATING
    FROM CUST A, CUST B
    WHERE A.RATING = B.RATING AND A.CNUM < B.CNUM;

38. Policy is to assign three salespeople to each customer
    SELECT C.CNAME, S.SNAME
    FROM CUST C, SALESPEOPLE S;

39. Display all customers located in cities where salesman Serres has customers
    SELECT *
    FROM CUST
    WHERE CITY IN (SELECT CITY FROM CUST WHERE SNUM = (SELECT SNUM FROM SALESPEOPLE WHERE SNAME = 'Serres'));
