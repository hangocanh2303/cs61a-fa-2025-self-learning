(define (if-program condition if-true if-false)
  `(if ,condition ,if-true ,if-false)
)

(define (square n) (* n n))

(define (pow-expr base exp)
(cond
   ((equal? exp 0) 1)
   ((equal? exp 1) `(* ,base 1))
   (else
       (if (even? exp)
         `(square ,(pow-expr base (quotient exp 2)))
         `(* ,base (square ,(pow-expr base (quotient exp 2))))
       )
   )
)
)

(define-macro (repeat n expr)
`(repeated-call ,n (lambda () ,expr)))

; Call zero-argument procedure f n times and return the final result.
(define (repeated-call n f)
(if (= n 1)
   (f)
   (begin (f) (repeated-call (- n 1) f))))

; Mục đích: thay thế tất cả những phần tử trong expr giống với old = new, còn khác old thì giữ nguyên, sau đó đánh giá biểu thức thu được

(define-macro (mystery-macro expr old new)
(mystery-helper expr old new))
(define (mystery-helper e o n)
(if (pair? e)
   (cons (mystery-helper (car e) o n) (mystery-helper (cdr e) o n))
   (if (eq? e o) n e)
)
)


(define-macro (assign sym1 sym2 expr1 expr2)
`(begin
    (define ,sym1 ,expr1)
    (define ,sym2 ',(eval expr2))
  )
)

(assign x y (+ 1 1) 3)
(assign x y y x)
(expect x 3)
(expect y 2)

(define z 'x)      ; z được gán với symbol x
(assign v w 2 z)   ; bây giờ v được gán 2 và w được gán symbol x
(assign v w w v)   ; hoán đổi giá trị của v và w
(expect v x)
(expect w 2)


(define-macro (switch expr cases)
   `(let ((val ,expr)) ,(cons
     'cond
       (map
         (lambda
             (case)
             (cons
              `(equal? val ,(car case))
              (cdr case)
             )
         )
         cases
       )
    )
   )
) ; with each cases pair, do something