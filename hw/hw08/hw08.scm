(define (ascending? s)
  (if (or (null? s) (null? (cdr s)))
    #t
  (if (<= (car s) (car (cdr s)))
    (ascending? (cdr s))
    #f
    )
  )
)

(define (my-filter pred s)
    (if (null? s) '()
      ; apply pred for first element of s + apply my-filter for cdr s
      (if (pred (car s))
        (cons (car s) (my-filter pred (cdr s)))
        (my-filter pred (cdr s))
      )
  )
)


(define (interleave lst1 lst2)
  (cond
     ((null? lst1) lst2)
     ((null? lst2) lst1)
     (else
       ; if lst1 and lst2 not null, return list with first value is lst1.first,
       ; second value is lst2.first and
       (cons (car lst1) (cons (car lst2) (interleave (cdr lst1) (cdr lst2))))
     )
  )
)


;(define (no-repeats s)
;  (define (count s x)
;    (if (null? s) 0
;      (if (not (= x (car s)))
;        (count (cdr s) x)
;        (+ 1 (count (cdr s) x))
;      )
;    )
;  )
;  (filter (lambda (x) (<= (count s x) 1))
;    s
;  )
;)

(define (no-repeats s)
  (if (null? s)
    nil
    (cons (car s)
      (no-repeats (filter (lambda (x) (not (= x (car s)))) (cdr s)))
    )
  )
)