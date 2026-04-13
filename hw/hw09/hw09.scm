(define (curry-cook formals body)
  (if (null? formals)
    body
    ; (cons `(lambda (,(car formals))) (curry-cook (cdr formals) body))
    ; (cons 'lambda (cons `(,(car formals)) `(,(curry-cook (cdr formals) body))))
    ; (cons 'lambda
    ; (cons (list (car formals))
    ; (list (curry-cook (cdr formals) body))))
    (list 'lambda
      (list (car formals))
      (curry-cook (cdr formals) body))
  )
)

(define (curry-consume curry args)
  (if (null? args)
    curry
    (curry-consume
      (curry (car args))
      (cdr args)
    )
  )
)

;(cond ((equal? (+ 1 1) 1) 2)
;      ((equal? (+ 1 1) 2) 4)
;      ((equal? (+ 1 1) 3) 6)
;)

(define-macro (switch expr options)
  (switch-to-cond (list 'switch expr options)))

;(define (switch-to-cond switch-expr)
;  (cons 'cond
;    (map
;      (lambda (option) ; với từng option trong danh sách: expr = option.first -> option.second
;        (cons
;          ;        'equal? (cons (car (cdr switch-expr))(cons (car option)))
;          'equal?
;          ;          (cdr option) ; biểu thức đơn
;          (cons (car (cdr switch-expr))
;            )
;          )
;        (car (cdr (cdr switch-expr))) ; (car options)
;        )
;      )
;    )
;  )


;(define (switch-to-cond switch-expr)
;  (cons 'cond
;    (map
;    (lambda (option)
;    (cons 'equal? (cons (car (cdr switch-expr)) (cons (car option) (cdr option)))) ; biểu thức đơn
;    )
;    (car (cdr (cdr switch-expr))) ; (car options)
;    )
;  )
;)

(define (switch-to-cond switch-expr)
  (cons 'cond
    (map
    (lambda (option)
      (cons (list 'equal? (car (cdr switch-expr)) (car option)) (cdr option)) ; biểu thức đơn
    )
    (car (cdr (cdr switch-expr))) ; (car options)
    )
  )
)