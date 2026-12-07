-- Maximum of Two Numbers

select d1.number as number1,
    d2.number as number2,
    case when d1.number > d2.number then d1.number
         else d2.number end as maximum_number
from deloitte_numbers d1
cross join deloitte_numbers d2;
