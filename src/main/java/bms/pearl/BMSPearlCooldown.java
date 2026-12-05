package bms.pearl;

import io.papermc.paper.event.player.PlayerItemCooldownEvent;
import org.bukkit.Material;
import org.bukkit.command.*;
import org.bukkit.event.*;
import org.bukkit.plugin.java.JavaPlugin;

/** Applies a minimum cooldown to normal ender pearls without reducing longer locks. */
public final class BMSPearlCooldown extends JavaPlugin implements Listener {
 private boolean enabled;
 private int cooldownTicks;
 private long adjusted;
 @Override public void onEnable() {
  saveDefaultConfig();readSettings();
  getServer().getPluginManager().registerEvents(this,this);
  selfTest();
  getLogger().info("Normal ender pearl cooldown enabled server-wide: "+cooldownTicks+" ticks ("+(cooldownTicks/20.0)+" seconds). Longer cooldowns are preserved.");
 }
 private void readSettings() {
  reloadConfig();enabled=getConfig().getBoolean("enabled",true);
  double seconds=getConfig().getDouble("cooldown-seconds",5.0);
  if(!Double.isFinite(seconds)||seconds<=0||seconds>3600) {seconds=5;getLogger().warning("Invalid cooldown-seconds; using 5 seconds.");}
  cooldownTicks=(int)Math.ceil(seconds*20.0);
 }
 static int apply(Material type,int existing,int minimum,boolean enabled,boolean cancelled) {
  if(!enabled || cancelled || type!=Material.ENDER_PEARL || existing<=0)return existing;
  return Math.max(existing,minimum);
 }
 @EventHandler(priority=EventPriority.HIGHEST,ignoreCancelled=true)
 public void onCooldown(PlayerItemCooldownEvent event) {
  int desired=apply(event.getType(),event.getCooldown(),cooldownTicks,enabled,event.isCancelled());
  if(desired!=event.getCooldown()){event.setCooldown(desired);adjusted++;}
 }
 private void selfTest() {
  check(apply(Material.ENDER_PEARL,20,100,true,false)==100,"1-second pearl becomes 5 seconds");
  check(apply(Material.ENDER_PEARL,100,100,true,false)==100,"5 seconds stays 5 seconds");
  check(apply(Material.ENDER_PEARL,200,100,true,false)==200,"longer anti-pearl locks are preserved");
  check(apply(Material.ENDER_PEARL,0,100,true,false)==0,"cooldown clearing is preserved");
  check(apply(Material.SHIELD,20,100,true,false)==20,"other materials are unchanged");
  check(apply(Material.ENDER_PEARL,20,100,false,false)==20,"disabled setting is respected");
  check(apply(Material.ENDER_PEARL,20,100,true,true)==20,"cancelled events are respected");
  getLogger().info("SELF-TEST PASS: 7 cooldown policy checks.");
 }
 private static void check(boolean condition,String description){if(!condition)throw new IllegalStateException(description);}
 @Override public boolean onCommand(CommandSender sender,Command command,String label,String[] args) {
  if(!sender.hasPermission("bms.pearlcooldown.admin")){sender.sendMessage("You do not have permission.");return true;}
  if(args.length>0 && args[0].equalsIgnoreCase("reload")){readSettings();sender.sendMessage("Pearl cooldown configuration reloaded.");}
  if(args.length>0 && args[0].equalsIgnoreCase("test"))selfTest();
  sender.sendMessage("BMSPearlCooldown: "+(enabled?"enabled":"disabled")+", "+(cooldownTicks/20.0)+" seconds, all worlds and game modes. Cooldown events extended since startup: "+adjusted+".");
  return true;
 }
}
