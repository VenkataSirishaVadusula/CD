/* Week 1: Two lex programs in one file. Save separate copies if desired.
   A) echo input: prints every character/token as-is.
   B) remove whitespace: outputs input but skips spaces/tabs/newlines.
   To use: save as week1_echo.l and compile: flex week1_echo.l && gcc lex.yy.c -lfl -o week1_echo
          save as week1_strip.l and compile similarly.
*/

/* ---------- Program A: echo (identity) ----------
%%*/
/* rules for echo program (uncomment to use this section) */
/*
.   { ECHO; }
\n  { ECHO; }
%%
int main(){ yylex(); return 0; }
*/

%%

/* ---------- Program B: remove whitespace ----------
   The rules below will ignore spaces, tabs and newlines and print other characters.
*/
[ \t]+    { /* skip whitespace */ }
\n        { /* skip newline */ }
.         { putchar(yytext[0]); }
%%
int main(){ yylex(); return 0; }
