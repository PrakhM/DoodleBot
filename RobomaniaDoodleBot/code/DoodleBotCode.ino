int M1 = 5;
int M2 = 6;
int M3 = 11;
int M4 = 9;

double vL = 77;
double vR = 81;
int v2 = 50;
int del = 500;
int tvr = 44;
int tvl = 50;

void setup() 
{
  pinMode(M1, OUTPUT);
  pinMode(M2, OUTPUT);
  pinMode(M3, OUTPUT);
  pinMode(M4, OUTPUT);
  pinMode(LED_BUILTIN, OUTPUT);
}
int f = 1;
void moveBot()
{
  while(f<2)
  {
    char path[] = {'S','L','L','R','R','L','R','E'};
    digitalWrite(LED_BUILTIN, LOW);
    for(int i = 0; i<sizeof(path) / sizeof(path[0]); i++)
    {
      if(path[i] == 'S')
      {
        delay(del);
        moveForward();
      }
      if(path[i] == 'L')
      {
        delay(del);
        moveLeft();
        delay(del);
        moveForward();
      }
      if(path[i] == 'R')
      {
        delay(del);
        moveRight();
        delay(del);
        moveForward();
      }
    }
    digitalWrite(LED_BUILTIN, HIGH);
    f = f+1;
  }
}

void moveForward()
{
  analogWrite(M1, vR);
  analogWrite(M3, vL);
  delay(3000);
  analogWrite(M1,0);
  analogWrite(M2,0);
  analogWrite(M3,0);
  analogWrite(M4,0);
}

void moveLeft()
{
  analogWrite(M1,tvl);
  analogWrite(M4,tvl);
  delay(1225);
  analogWrite(M1,0);
  analogWrite(M2,0);
  analogWrite(M3,0);
  analogWrite(M4,0);
}

void moveRight()
{
  analogWrite(M2,tvr+3);
  analogWrite(M3,tvr);
  delay(1312);
  analogWrite(M1,0);
  analogWrite(M2,0);
  analogWrite(M3,0);
  analogWrite(M4,0);
}

void loop()
{moveBot();}
