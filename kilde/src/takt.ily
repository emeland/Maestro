#(define (merk v) (make-music 'ContextSpeccedMusic 'context-type 'Score 'element (make-music 'PropertySet 'symbol 'rehearsalMark 'value v)))
#(define (merkfold m)
  (if (ly:music? m) (begin
    (if (eq? (ly:music-property m 'name) 'VoltaRepeatedMusic)
      (let ((a (ly:music-property m 'elements)))
        (if (and (pair? a) (> (length a) 1))
          (ly:music-set-property! m 'elements
            (let loop ((k a) (i 0)) (if (null? k) '()
              (cons (make-sequential-music (list (merk (if (null? (cdr k)) 900 901)) (car k))) (loop (cdr k) (+ i 1)))))))))
    (merkfold (ly:music-property m 'element)) (for-each merkfold (let ((e (ly:music-property m 'elements))) (if (pair? e) e '())))))
  m)
#(define toplevel-score-handler
  (lambda (score)
    (let ((s (ly:make-score (merkfold (ly:music-deep-copy (ly:score-music score))))))
      (for-each (lambda (d) (ly:score-add-output-def! s d)) (reverse (ly:score-output-defs score)))
      (collect-scores-for-book s))))
\midi { \context { \Score \consists #(lambda (context) (make-performer
 ((stop-translation-timestep tr) (let ((m (ly:context-current-moment context)) (p (ly:context-property context 'measurePosition #f)) (l (ly:context-property context 'measureLength #f)))
  (if p (format #t "TAKT ~a ~a ~a ~a M~a\n" (ly:moment-main m) (ly:moment-main p) (if (ly:moment? l) (ly:moment-main l) l) (ly:context-property context 'timeSignatureFraction #f) (ly:context-property context 'rehearsalMark 0))))))) } }
