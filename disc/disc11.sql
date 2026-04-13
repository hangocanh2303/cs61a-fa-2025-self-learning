CREATE TABLE pizzas (name TEXT, open INTEGER, close INTEGER);

INSERT INTO pizzas VALUES
  ("Artichoke", 12, 15),
  ("La Val's", 11, 22),
  ("Sliver", 11, 20),
  ("Cheeseboard", 16, 23),
  ("Emilia's", 13, 18);

CREATE TABLE meals (meal TEXT, time INTEGER);

INSERT INTO meals VALUES
  ("breakfast", 11),
  ("lunch", 13),
  ("dinner", 19),
  ("snack", 22);

-- Pizza places that open before 1pm in alphabetical order
select name from pizzas where open < 13 order by name desc;

-- Pizza places and the duration of a study break that ends at 14 o'clock
SELECT name, max(14 - open, 0) as duration from pizzas order by duration desc;

-- Pizza places that are open for late-night-snack time and when they close
SELECT piz.name || " closes at " || piz.close AS status
FROM pizzas as piz join meals as mea
WHERE mea.meal = 'snack' and piz.close >= mea.time;

-- Two meals at the same place
SELECT  mea1.meal AS first, mea2.meal AS second, name
FROM meals as mea1, meals as mea2, pizzas
WHERE mea1.meal != mea2.meal
   and (mea2.time - mea1.time > 6)
   and pizzas.open <= mea1.time
   and pizzas.close >= mea2.time;


CREATE TABLE finals AS
  SELECT "RSF" AS hall, "61A" as course UNION
  SELECT "Wheeler"    , "61A"           UNION
  SELECT "Pimentel"   , "61A"           UNION
  SELECT "Li Ka Shing", "61A"           UNION
  SELECT "RSF"        , "61B"           UNION
  SELECT "Wheeler"    , "61B"           UNION
  SELECT "Morgan"     , "61B"           UNION
  SELECT "Wheeler"    , "61C"           UNION
  SELECT "Pimentel"   , "61C"           UNION
  SELECT "Soda 306"   , "10"            UNION
  SELECT "RSF"        , "70";

CREATE TABLE sizes AS
  SELECT "RSF" AS room, 900 as seats    UNION
  SELECT "Wheeler"    , 700             UNION
  SELECT "Pimentel"   , 500             UNION
  SELECT "Li Ka Shing", 300             UNION
  SELECT "Morgan"     , 100             UNION
  SELECT "Soda 306"   , 80              UNION
  SELECT "Soda 310"   , 40              UNION
  SELECT "Soda 320"   , 30;

SELECT course, sum(siz.seats) AS total
  FROM finals as fin join sizes as siz ON fin.hall = siz.room
  GROUP BY fin.course HAVING count(fin.hall) > 1;

SELECT fin1.course, count(distinct fin1.hall) AS shared
  FROM finals as fin1, finals as fin2 WHERE fin1.hall = fin2.hall and fin1.course != fin2.course
  GROUP BY fin1.course;
