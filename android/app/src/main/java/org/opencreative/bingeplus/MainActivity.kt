package org.opencreative.bingeplus
import android.app.Activity
import android.os.Bundle
import android.view.Gravity
import android.view.KeyEvent
import android.widget.TextView
import android.widget.LinearLayout
class MainActivity : Activity() {
 private lateinit var status: TextView
 override fun onCreate(savedInstanceState: Bundle?) { super.onCreate(savedInstanceState)
  val root=LinearLayout(this).apply { orientation=LinearLayout.VERTICAL;gravity=Gravity.CENTER;setPadding(40,40,40,40);setBackgroundColor(0xFF090D18.toInt()) }
  val heading=TextView(this).apply { text="BINGE+";textSize=34f;setTextColor(0xFFFFFFFF.toInt());gravity=Gravity.CENTER }
  status=TextView(this).apply { text="TV launcher starter\nUse the web prototype for the full demo.";textSize=16f;setTextColor(0xFFB6A5FF.toInt());gravity=Gravity.CENTER;setPadding(0,24,0,0) }
  root.addView(heading);root.addView(status);setContentView(root)
 }
 override fun onKeyDown(keyCode:Int,event:KeyEvent?):Boolean { status.text="Remote key received: $keyCode";return super.onKeyDown(keyCode,event) }
}
