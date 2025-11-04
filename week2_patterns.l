/* Week 2: Lexical analyzer to identify patterns and ignore redundant whitespace.
   Compile: flex week2_patterns.l && gcc lex.yy.c -lfl -o week2_patterns
   Run: ./week2_patterns < input.txt
*/
%option noyywrap
%%
[ \t\n]+            { /* ignore redundant whitespace, tabs and newlines */ }
"if"|"else"|"while"|"return"    { printf("<KEYWORD,%s>\n", yytext); }
[0-9]+               { printf("<NUMBER,%s>\n", yytext); }
[a-zA-Z_][a-zA-Z0-9_]* { printf("<IDENT,%s>\n", yytext); }
"=="|"<="|">="|"!="|"="|"<"|">" { printf("<OP,%s>\n", yytext); }
"{"|"}"|"(" | ")" | ";" | "," { printf("<SYMBOL,%s>\n", yytext); }
.                    { printf("<CHAR,%s>\n", yytext); }
%%
int main(){ yylex(); return 0; }
