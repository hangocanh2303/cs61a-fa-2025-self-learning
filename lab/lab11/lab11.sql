CREATE table newest AS
  SELECT title, year
    from titles
     order by year desc
       limit 10;


CREATE table dog_movies AS 
  SELECT tit.title, prin.character
    from titles as tit, principals as prin
      on tit.tconst = prin.tconst and prin.character like '%dog%';



CREATE table leads AS 
 select names.name, count(principals.ordering) as lead_roles
  from names, principals
    on names.nconst = principals.nconst
       where principals.ordering = 1
       group by names.nconst
       having count(*) > 10;



CREATE table long_movies AS 
  SELECT (year / 10 * 10) || 's' as decade,  count(*) as count
       from titles
        where runtime > 180
         group by decade;



