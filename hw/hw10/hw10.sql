CREATE TABLE parents (parent TEXT, child TEXT);

INSERT INTO parents VALUES
  ('ace', 'bella'),
  ('ace', 'charlie'),
  ('daisy', 'hank'),
  ('finn', 'ace'),
  ('finn', 'daisy'),
  ('finn', 'ginger'),
  ('ellie', 'finn');

CREATE TABLE dogs (name TEXT, fur TEXT, height INTEGER);

INSERT INTO dogs VALUES
  ('ace',     'long',  26),
  ('bella',   'short', 52),
  ('charlie', 'long',  47),
  ('daisy',   'long',  46),
  ('ellie',   'short', 35),
  ('finn',    'curly', 32),
  ('ginger',  'short', 28),
  ('hank',    'curly', 31);

CREATE TABLE sizes (size TEXT, min INTEGER, max INTEGER);

INSERT INTO sizes VALUES
  ('toy',      24, 28),
  ('mini',     28, 35),
  ('medium',   35, 45),
  ('standard', 45, 60);


-- All dogs with parents ordered by decreasing height of their parent
CREATE TABLE by_parent_height AS
      SELECT child from parents, dogs
             on parents.parent = dogs.name order by height desc;


-- The size of each dog
CREATE TABLE size_of_dogs AS
  SELECT name, size from dogs, sizes on dogs.height > sizes.min and dogs.height <= sizes.max;


-- [Optional] Filling out this helper table is recommended
CREATE TABLE siblings AS
--   SELECT d1.name as first, d2.name as second
--       from dogs as d1 join dogs as d2 join parents as p
--       on d1.name != d2.name and d1.name =
    select p1.child as first, p2.child as second
         from parents as p1 join parents as p2
         on p1.parent = p2.parent and p1.child < p2.child;

-- sqlite> SELECT * FROM sentences;
-- The two siblings, bella and charlie, have the same size: standard
-- The two siblings, ace and ginger, have the same size: toy
-- select siz1.name,  siz2.name from size_of_dogs as siz1, size_of_dogs as siz2 where siz1.size = siz2.size and siz1.name < siz2.name;

-- Sentences about siblings that are the same size
CREATE TABLE sentences AS
  SELECT "The two siblings, " || sib.first || " and " || sib.second || ", " || "have the same size: " || siz1.size
   from siblings as sib
      join size_of_dogs as siz1 on siz1.name = sib.first
      join size_of_dogs as siz2 on siz2.name = sib.second
       where siz1.size = siz2.size;


-- Height range for each fur type where all of the heights differ by no more than 30% from the average height
CREATE TABLE low_variance AS
--   SELECT avg(height)
--     from dogs
--     group by dogs.fur;
    select d.fur, (max(d.height) - min(d.height)) as height_range
        from dogs as d
        group by d.fur
        having (min(height) >= 0.7 * avg(d.height)) and (max(height) <= 1.3 * avg(d.height));


-- select sib.first, siz.size
--   from siblings as sib join size_of_dogs as siz
--   on sib.first = siz.name;
--
-- select sib.second, siz.size
--   from siblings as sib join size_of_dogs as siz
--   on sib.second = siz.name;
--
-- select sib.first, sib.second
--   from siblings as sib
--   join size_of_dogs as siz1 on siz1.name = sib.first
--   join size_of_dogs as siz2 on siz2.name = sib.second
--   where siz1.size = siz2.size;
