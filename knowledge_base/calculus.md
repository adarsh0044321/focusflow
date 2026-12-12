# Calculus Reference

## Limits
- lim_{x->a} c = c, lim_{x->a} x = a
- Sum/Difference: lim (f +/- g) = lim f +/- lim g
- Product: lim (f*g) = (lim f)(lim g)
- Quotient: lim (f/g) = (lim f)/(lim g), g != 0
- L'Hospital's Rule: if 0/0 or inf/inf, lim f/g = lim f'/g' (when limit exists)
- Notable limits: lim_{x->0} sin(x)/x = 1, lim_{x->0} (1-cos x)/x = 0, lim_{x->0} (e^x - 1)/x = 1, lim_{x->inf} (1 + 1/x)^x = e

## Derivatives
- Definition: f'(x) = lim_{h->0} (f(x+h) - f(x))/h
- Power rule: d/dx x^n = n*x^(n-1)
- Constant multiple/sum: (c*f)' = c*f', (f+g)' = f' + g'
- Product rule: (f*g)' = f'*g + f*g'
- Quotient rule: (f/g)' = (f'*g - f*g')/g^2
- Chain rule: d/dx f(g(x)) = f'(g(x)) * g'(x)

## Common Derivatives
- d/dx sin x = cos x
- d/dx cos x = -sin x
- d/dx tan x = sec^2 x
- d/dx cot x = -csc^2 x
- d/dx sec x = sec x * tan x
- d/dx csc x = -csc x * cot x
- d/dx e^x = e^x, d/dx a^x = a^x * ln(a)
- d/dx ln x = 1/x, d/dx log_a x = 1/(x*ln a)
- d/dx arcsin x = 1/sqrt(1-x^2)
- d/dx arccos x = -1/sqrt(1-x^2)
- d/dx arctan x = 1/(1+x^2)

## Applications of Derivatives
- Critical points: f'(x)=0 or undefined. First derivative test for local extrema.
- Second derivative: f''>0 concave up (local min), f''<0 concave down (local max), inflection where f'' changes sign.
- Mean Value Theorem: if f continuous on [a,b], differentiable on (a,b), exists c with f'(c)=(f(b)-f(a))/(b-a).
- Tangent line at (a,f(a)): y - f(a) = f'(a)(x-a). Linear approx: f(x) ~ f(a)+f'(a)(x-a).

## Integrals
- Antiderivative: F'(x)=f(x) => ∫ f(x) dx = F(x) + C
- Power rule: ∫ x^n dx = x^(n+1)/(n+1) + C, n != -1
- ∫ 1/x dx = ln|x| + C
- ∫ e^x dx = e^x + C, ∫ a^x dx = a^x/ln(a) + C
- ∫ sin x dx = -cos x + C
- ∫ cos x dx = sin x + C
- ∫ sec^2 x dx = tan x + C
- ∫ csc^2 x dx = -cot x + C
- ∫ sec x tan x dx = sec x + C
- ∫ 1/(1+x^2) dx = arctan x + C
- ∫ 1/sqrt(1-x^2) dx = arcsin x + C

## Integration Techniques
- Substitution (u-sub): ∫ f(g(x))g'(x) dx = ∫ f(u) du
- Integration by parts: ∫ u dv = u*v - ∫ v du (LIATE rule for choosing u)
- Partial fractions: decompose rational P(x)/Q(x) into simpler fractions.
- Trig substitution: sqrt(a^2-x^2) -> x=a*sinθ, sqrt(a^2+x^2) -> x=a*tanθ, sqrt(x^2-a^2) -> x=a*secθ.

## Definite Integrals
- Fundamental Theorem of Calculus: ∫_a^b f(x) dx = F(b) - F(a)
- Properties: ∫_a^a f=0, ∫_a^b f = -∫_b^a f, ∫_a^b (f+g)=∫_a^b f + ∫_a^b g
- Area between curves: A = ∫_a^b (top - bottom) dx
- Volume (disk): V = pi * ∫_a^b [R(x)]^2 dx; washer: V = pi * ∫_a^b (R^2 - r^2) dx
- Arc length: L = ∫_a^b sqrt(1 + (dy/dx)^2) dx

## Series
- Geometric series: sum_{n=0}^{inf} ar^n = a/(1-r) if |r|<1, else diverges.
- p-series: sum 1/n^p converges if p>1.
- Taylor series: f(x) = sum_{n=0}^{inf} f^(n)(a)/n! * (x-a)^n
- Maclaurin (a=0): e^x = sum x^n/n!, sin x = sum (-1)^n x^(2n+1)/(2n+1)!, cos x = sum (-1)^n x^(2n)/(2n)!, ln(1+x)=sum (-1)^(n+1) x^n/n.
- Tests: ratio test, root test, integral test, comparison, alternating series test.
