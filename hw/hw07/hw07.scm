(define (square n) (* n n))

(define (pow base exp)
  (if (= exp 0) 1
    (if (even? exp)
    (square (pow base (/ exp 2)))
    (* base (pow base (- exp 1)))
    )
  )
)
;(define (pow base exp)
;  (cond ((= exp 0) 1)
;        ((even? exp) (square (pow base (/ exp 2))))
;        (else (* base (pow base (- exp 1)))))
;)

(define (repeatedly-cube n x)
  (if (zero? n)
      x
      (begin (define y (repeatedly-cube (- n 1) x)) (* y y y ))))

;(define (repeatedly-cube n x)
;  (if (zero? n)
;      x
;      (begin (define y 3) (pow (repeatedly-cube (- n 1) x) y))))

;(define (repeatedly-cube n x)
;  (if (zero? n)
;    x
;    (pow (repeatedly-cube (- n 1) x) 3)
;    )
;  )
(define (cddr s) (cdr (cdr s)))

(define (cadr s) (car (cdr s)))

(define (caddr s) (car (cddr s)))
