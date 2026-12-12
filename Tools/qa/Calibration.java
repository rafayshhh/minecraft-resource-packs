package qa;
import java.io.*;
import java.lang.reflect.*;
import java.util.concurrent.*;
public class Calibration {
 static Object mc;static final Class<?>[] NONE={};
 static Class<?> c(String n)throws Exception{return Class.forName(n);}
 static Object field(Object o,String n)throws Exception{return o.getClass().getField(n).get(o);}
 static Object call(Object o,String n,Class<?>[] t,Object... a)throws Exception{return o.getClass().getMethod(n,t).invoke(o,a);}
 static Object run(Callable<Object> t)throws Exception{return ((Future<?>)call(mc,"a",new Class[]{Callable.class},t)).get(30,TimeUnit.SECONDS);}
 static void cmd(String s)throws Exception{run(()->{call(field(mc,"h"),"e",new Class[]{String.class},s);return null;});Thread.sleep(150);}
 static void checks()throws Exception{
  while((mc=c("ave").getMethod("A").invoke(null))==null||field(mc,"m")==null)Thread.sleep(200);
  run(()->{call(mc,"a",new Class[]{String.class,String.class,c("adp")},"Armor studio","Armor studio",null);return null;});
  while(field(mc,"h")==null)Thread.sleep(200);Thread.sleep(5000);
  cmd("/gamemode survival StudioQA");cmd("/difficulty peaceful");cmd("/tp StudioQA 8.5 4 3.5 0 6");cmd("/time set 6000");cmd("/weather clear 10000");
  try(PrintWriter out=new PrintWriter("calibration.csv")){
   out.println("sample,screen,width,height,display_width,display_height,active,visible,player_x,player_y,player_z");
   System.out.println("CALIBRATION_START");
   for(int i=0;i<40;i++){
    final int index=i;
    String line=(String)run(()->{
     Object screen=field(mc,"m"),p=field(mc,"h");Class<?> display=c("org.lwjgl.opengl.Display");
     return index+","+(screen==null?"none":screen.getClass().getName())+","+field(mc,"d")+","+field(mc,"e")+","+display.getMethod("getWidth").invoke(null)+","+display.getMethod("getHeight").invoke(null)+","+display.getMethod("isActive").invoke(null)+","+display.getMethod("isVisible").invoke(null)+","+field(p,"s")+","+field(p,"t")+","+field(p,"u");
    });out.println(line);out.flush();Thread.sleep(500);
   }
  }
  System.out.println("CALIBRATION_COMPLETE");run(()->{call(mc,"m",NONE);return null;});
 }
 public static void main(String[] args)throws Exception{
  Thread t=new Thread(()->{try{checks();}catch(Throwable e){e.printStackTrace();System.exit(2);}});t.setDaemon(true);t.start();
  c("net.minecraft.client.main.Main").getMethod("main",String[].class).invoke(null,(Object)args);
 }
}
