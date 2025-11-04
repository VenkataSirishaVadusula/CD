/* Week 4: Two parsers in one C program:
   1) Shunting-yard algorithm (operator precedence) to convert infix to postfix and evaluate.
   2) Recursive descent parser for simple arithmetic expressions.
   Compile: gcc week4_parsers.c -o week4_parsers -lm
*/
#include <stdio.h>
#include <stdlib.h>
#include <ctype.h>
#include <string.h>
#include <math.h>

/* ---------- Shunting-yard: convert infix to postfix and evaluate ---------- */
int prec(char op){
    if(op=='+'||op=='-') return 1;
    if(op=='*'||op=='/') return 2;
    if(op=='^') return 3;
    return 0;
}
double apply_op(double a, double b, char op){
    switch(op){
        case '+': return a+b;
        case '-': return a-b;
        case '*': return a*b;
        case '/': return a/b;
        case '^': return pow(a,b);
    }
    return 0;
}
double eval_infix(const char* expr){
    // simple two-stack algorithm (numbers stack and ops stack)
    double values[256]; int vtop=-1;
    char ops[256]; int otop=-1;
    for(int i=0; expr[i]; ){
        if(isspace(expr[i])){ i++; continue; }
        if(isdigit(expr[i]) || expr[i]=='.'){
            char numbuf[64]; int p=0;
            while(isdigit(expr[i])||expr[i]=='.') numbuf[p++]=expr[i++];
            numbuf[p]=0; values[++vtop]=atof(numbuf);
        } else if(expr[i]=='('){
            ops[++otop]=expr[i++]; 
        } else if(expr[i]==')'){
            while(otop>=0 && ops[otop]!='('){
                double b=values[vtop--], a=values[vtop--]; char op=ops[otop--];
                values[++vtop]=apply_op(a,b,op);
            }
            if(otop>=0) otop--; i++;
        } else {
            char op = expr[i++];
            while(otop>=0 && prec(ops[otop]) >= prec(op)){
                double b=values[vtop--], a=values[vtop--]; char op2=ops[otop--];
                values[++vtop]=apply_op(a,b,op2);
            }
            ops[++otop]=op;
        }
    }
    while(otop>=0){
        double b=values[vtop--], a=values[vtop--]; char op=ops[otop--];
        values[++vtop]=apply_op(a,b,op);
    }
    return values[vtop];
}

/* ---------- Recursive descent parser for expressions (E -> T {(+|-) T}) ---------- */
const char *p;
double parseE(); double parseT(); double parseF();
void skipws(){ while(*p && isspace(*p)) p++; }
double parseF(){
    skipws();
    if(*p=='('){ p++; double v=parseE(); skipws(); if(*p==')') p++; return v; }
    char buf[64]; int i=0;
    while(isdigit(*p)||*p=='.') buf[i++]=*p++;
    buf[i]=0; return atof(buf);
}
double parseT(){ double v=parseF(); skipws(); while(*p=='*' || *p=='/'){ char op=*p++; double w=parseF(); if(op=='*') v*=w; else v/=w; skipws(); } return v; }
double parseE(){ double v=parseT(); skipws(); while(*p=='+' || *p=='-'){ char op=*p++; double w=parseT(); if(op=='+') v+=w; else v-=w; skipws(); } return v; }

int main(){
    char expr[512];
    printf("Enter an arithmetic expression: ");
    if(!fgets(expr, sizeof(expr), stdin)) return 0;
    expr[strcspn(expr,"\n")] = 0;
    printf("Shunting-yard eval: %.6f\n", eval_infix(expr));
    p = expr;
    printf("Recursive-descent eval: %.6f\n", parseE());
    return 0;
}
