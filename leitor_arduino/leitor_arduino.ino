#include <Wire.h>
#include <MPU9250.h>
int x = 0;

//Cria o objeto que representa o sensor do giroscopio
MPU9250 imu;

void setup(){
  //inicia a porta serial
  Serial.begin(115200);
  //Incia a biblioteca Wire, permitindo se comunicar com o giroscopio
  Wire.begin();
  pinMode(6,INPUT_PULLUP);
  //endereço I²C do sensor, 0x68 é o padrao, mas pode mudar para 0x69 se o pino AD0 estiver no high
  //a funçao imu.setup inicia o sensor e calibra ele. Se estiver ligado, reinicia
  if (!imu.setup(0x68)){
      Serial.println("IMU não encontrado, tente novamente");
      while(1);
  }
  pinMode(7, OUTPUT);
}

void luzinha_do_aviao(){
  if(((x/5)%2) == 1){
    digitalWrite(7, HIGH);
  }
  else{
    digitalWrite(7, LOW);
  }
  
}

void loop(){
  //Atualiza as informações do IMU
  imu.update();

  Serial.print(imu.getAccX());
  Serial.print(",");
  Serial.print(imu.getAccY());
  Serial.print(",");
  Serial.print(imu.getAccZ());
  Serial.print(",");
  
  Serial.print(imu.getGyroX());
  Serial.print(",");
  Serial.print(imu.getGyroY());
  Serial.print(",");
  Serial.print(imu.getGyroZ());
  Serial.print(",");
  
  Serial.print(imu.getMagX());
  Serial.print(",");
  Serial.print(imu.getMagY());
  Serial.print(",");
  Serial.print(imu.getMagZ());
  Serial.print(",");

  Serial.println(digitalRead(6));

  delay(10);

  if (digitalRead(6)==LOW){
    digitalWrite(7,HIGH);
  }else{
    digitalWrite(7,LOW);
  }

  //luzinha_do_aviao();

  x += 1;
  if(x>100){
    x=1;
  }

}